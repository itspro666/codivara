package com.backendatlas.learning;

import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.scheduling.annotation.Scheduled;
import org.springframework.stereotype.Component;

/**
 * Removes quiz-session envelopes after a seven-day recovery window.
 * Attempts and answers are stored independently and are not deleted here.
 * A bounded batch avoids turning cleanup into a long-running table lock.
 */
@Component
public class ExpiredQuizSessionReconciler {
    private static final String DELETE_EXPIRED_SESSIONS_SQL = """
        DELETE FROM quiz_sessions
        WHERE COALESCE(submitted_at, expires_at) < CURRENT_TIMESTAMP(6) - INTERVAL 7 DAY
        ORDER BY id
        LIMIT 500
        """;

    private final JdbcTemplate jdbc;

    public ExpiredQuizSessionReconciler(JdbcTemplate jdbc) {
        this.jdbc = jdbc;
    }

    @Scheduled(fixedDelay = 300_000L)
    public void removeExpiredSessions() {
        jdbc.update(DELETE_EXPIRED_SESSIONS_SQL);
    }
}
