package com.backendatlas.playground;

import com.backendatlas.dsa.DsaJudgeProperties;
import org.springframework.http.HttpStatus;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.server.ResponseStatusException;

import java.time.Instant;
import java.time.ZoneOffset;
import java.time.format.DateTimeFormatter;

/**
 * Reserves account-scoped execution capacity using a single locked row per user.
 * This stores counters only: source code, stdin and program output are never persisted.
 */
@Service
public class CodePlaygroundQuotaService {
    private static final DateTimeFormatter MINUTE_KEY = DateTimeFormatter.ofPattern("yyyyMMddHHmm").withZone(ZoneOffset.UTC);
    private static final DateTimeFormatter DAY_KEY = DateTimeFormatter.ofPattern("yyyyMMdd").withZone(ZoneOffset.UTC);

    private final JdbcTemplate jdbc;
    private final DsaJudgeProperties properties;

    public CodePlaygroundQuotaService(JdbcTemplate jdbc, DsaJudgeProperties properties) {
        this.jdbc = jdbc;
        this.properties = properties;
    }

    @Transactional
    public void reserve(long userId) {
        Instant now = Instant.now();
        String minuteBucket = MINUTE_KEY.format(now);
        String dayBucket = DAY_KEY.format(now);
        jdbc.update("""
            INSERT INTO code_playground_usage(user_id,minute_bucket,minute_count,day_bucket,day_count)
            VALUES(?,?,0,?,0)
            ON DUPLICATE KEY UPDATE user_id=VALUES(user_id)
            """, userId, minuteBucket, dayBucket);

        Usage current = jdbc.queryForObject("""
            SELECT minute_bucket,minute_count,day_bucket,day_count
            FROM code_playground_usage WHERE user_id=? FOR UPDATE
            """, (rs, rowNum) -> new Usage(rs.getString("minute_bucket"), rs.getInt("minute_count"),
                rs.getString("day_bucket"), rs.getInt("day_count")), userId);
        if (current == null) {
            throw new ResponseStatusException(HttpStatus.SERVICE_UNAVAILABLE, "Playground capacity is unavailable.");
        }

        int minuteCount = minuteBucket.equals(current.minuteBucket()) ? current.minuteCount() : 0;
        int dayCount = dayBucket.equals(current.dayBucket()) ? current.dayCount() : 0;
        int perMinute = clamp(properties.getPlaygroundMaxRunsPerMinute(), 1, 10);
        int perDay = clamp(properties.getPlaygroundMaxRunsPerDay(), perMinute, 100);
        if (minuteCount >= perMinute) {
            throw new ResponseStatusException(HttpStatus.TOO_MANY_REQUESTS,
                "Playground rate limit reached. Please wait for the next minute.");
        }
        if (dayCount >= perDay) {
            throw new ResponseStatusException(HttpStatus.TOO_MANY_REQUESTS,
                "Daily playground limit reached. Please try again tomorrow.");
        }
        jdbc.update("""
            UPDATE code_playground_usage
            SET minute_bucket=?, minute_count=?, day_bucket=?, day_count=?
            WHERE user_id=?
            """, minuteBucket, minuteCount + 1, dayBucket, dayCount + 1, userId);
    }

    private int clamp(int value, int min, int max) { return Math.max(min, Math.min(value, max)); }
    private record Usage(String minuteBucket, int minuteCount, String dayBucket, int dayCount) {}
}
