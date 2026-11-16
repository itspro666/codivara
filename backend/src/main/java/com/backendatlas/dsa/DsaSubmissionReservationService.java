package com.backendatlas.dsa;

import com.fasterxml.jackson.core.type.TypeReference;
import com.fasterxml.jackson.databind.ObjectMapper;
import org.springframework.http.HttpStatus;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.server.ResponseStatusException;

import java.nio.charset.StandardCharsets;
import java.util.List;
import java.util.Map;
import java.util.Set;

/**
 * Creates an account-scoped submission and snapshots its reviewed exercise contract/testcases.
 * Exercise-row locking serializes this snapshot with administrator edits and review transitions.
 */
@Service
public class DsaSubmissionReservationService {
    private static final int MAX_TEST_CASES = 50;
    private static final Set<String> ALLOWED_LANGUAGES = Set.of("python", "java", "cpp", "javascript");
    private final JdbcTemplate jdbc;
    private final DsaJudgeProperties properties;
    private final ObjectMapper mapper;

    public DsaSubmissionReservationService(JdbcTemplate jdbc, DsaJudgeProperties properties, ObjectMapper mapper) {
        this.jdbc = jdbc;
        this.properties = properties;
        this.mapper = mapper;
    }

    @Transactional
    public Reservation reserve(long userId, long exerciseId, String publicId, String language, String codeSha256) {
        List<Long> exerciseIds = jdbc.query("""
            SELECT id FROM dsa_exercises WHERE id=? AND status='PUBLISHED' FOR UPDATE
            """, (rs, rowNum) -> rs.getLong(1), exerciseId);
        if (exerciseIds.isEmpty()) {
            throw new ResponseStatusException(HttpStatus.NOT_FOUND, "Published exercise not found.");
        }

        List<Map<String, Object>> configs = jdbc.queryForList("""
            SELECT input_contract AS inputContract,output_contract AS outputContract,
                   supported_languages AS supportedLanguages,time_limit_ms AS timeLimitMs,
                   memory_limit_mb AS memoryLimitMb
            FROM dsa_exercise_judge_configs WHERE exercise_id=? AND status='READY' FOR UPDATE
            """, exerciseId);
        if (configs.isEmpty()) {
            throw new ResponseStatusException(HttpStatus.CONFLICT, "Online judging is not enabled for this exercise yet.");
        }
        Map<String, Object> config = configs.getFirst();
        if (!parseLanguages(config.get("supportedLanguages")).contains(language)) {
            throw new ResponseStatusException(HttpStatus.BAD_REQUEST, "This language is not enabled for the exercise.");
        }

        List<Map<String, Object>> cases = jdbc.queryForList("""
            SELECT id,title,stdin_data AS stdinData,expected_stdout AS expectedStdout,is_hidden AS hidden
            FROM dsa_exercise_test_cases WHERE exercise_id=? AND status='APPROVED'
            ORDER BY sort_order,id LIMIT 50
            """, exerciseId);
        if (cases.size() < 3 || cases.stream().noneMatch(c -> Boolean.TRUE.equals(c.get("hidden"))) ||
            cases.stream().noneMatch(c -> !Boolean.TRUE.equals(c.get("hidden")))) {
            throw new ResponseStatusException(HttpStatus.SERVICE_UNAVAILABLE,
                "This exercise does not yet have a reviewed public and hidden testcase set.");
        }

        List<Integer> accountStates = jdbc.query(
            "SELECT CAST(enabled AS UNSIGNED) FROM app_users WHERE id=? FOR UPDATE",
            (rs, rowNum) -> rs.getInt(1), userId);
        // query(...) returns an empty list for a deleted/missing account; queryForObject
        // would throw EmptyResultDataAccessException and turn this expected auth failure
        // into an unhandled 500 response.
        if (accountStates.isEmpty() || accountStates.getFirst() != 1) {
            throw new ResponseStatusException(HttpStatus.UNAUTHORIZED, "The account is disabled or unavailable.");
        }
        Integer minute = jdbc.queryForObject("""
            SELECT COUNT(*) FROM dsa_code_submissions
            WHERE user_id=? AND submitted_at >= CURRENT_TIMESTAMP(6) - INTERVAL 1 MINUTE
            """, Integer.class, userId);
        Integer day = jdbc.queryForObject("""
            SELECT COUNT(*) FROM dsa_code_submissions
            WHERE user_id=? AND submitted_at >= CURRENT_TIMESTAMP(6) - INTERVAL 1 DAY
            """, Integer.class, userId);
        if (minute != null && minute >= Math.max(1, Math.min(properties.getMaxSubmissionsPerMinute(), 10))) {
            throw new ResponseStatusException(HttpStatus.TOO_MANY_REQUESTS,
                "Submission rate limit reached. Please wait one minute before trying again.");
        }
        if (day != null && day >= Math.max(1, Math.min(properties.getMaxSubmissionsPerDay(), 100))) {
            throw new ResponseStatusException(HttpStatus.TOO_MANY_REQUESTS,
                "Daily submission limit reached. Try again tomorrow.");
        }

        int visible = (int) cases.stream().filter(c -> !Boolean.TRUE.equals(c.get("hidden"))).count();
        jdbc.update("""
            INSERT INTO dsa_code_submissions(public_id,user_id,exercise_id,language_slug,code_sha256,verdict,
              total_test_cases,visible_test_cases)
            VALUES(?,?,?,?,?,'RUNNING',?,?)
            """, publicId, userId, exerciseId, language, codeSha256, cases.size(), visible);
        Long id = jdbc.queryForObject("SELECT id FROM dsa_code_submissions WHERE public_id=?", Long.class, publicId);
        jdbc.update("""
            INSERT INTO dsa_user_exercise_attempts(user_id,exercise_id,attempt_count,attempt_status,notes)
            VALUES(?,?,1,'CODE_SUBMITTED',?)
            ON DUPLICATE KEY UPDATE attempt_count=attempt_count+1,attempt_status='CODE_SUBMITTED',
              notes=VALUES(notes),last_attempt_at=CURRENT_TIMESTAMP(6)
            """, userId, exerciseId, "Online judge submission " + publicId);
        return new Reservation(id, config, cases);
    }

    private List<String> parseLanguages(Object raw) {
        try {
            String json = raw instanceof byte[] bytes ? new String(bytes, StandardCharsets.UTF_8) : String.valueOf(raw);
            List<String> languages = mapper.readValue(json, new TypeReference<>() {});
            return languages.stream().filter(ALLOWED_LANGUAGES::contains).distinct().toList();
        } catch (Exception ex) {
            throw new ResponseStatusException(HttpStatus.CONFLICT, "The judge language configuration is invalid.");
        }
    }

    public record Reservation(long submissionId, Map<String, Object> config, List<Map<String, Object>> testCases) {}
}
