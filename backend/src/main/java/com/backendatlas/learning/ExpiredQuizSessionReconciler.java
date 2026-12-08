package com.backendatlas.learning;

import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.scheduling.annotation.Scheduled;
import org.springframework.stereotype.Component;

/**
 * Removes quiz-session envelopes after a seven-day recovery window.
 * Attempts and answers are stored independently and are not deleted here.
 * Separate indexed predicates and bounded batches avoid full-table cleanup scans.
 */
@Component
public class ExpiredQuizSessionReconciler {
    private static final String DELETE_SUBMITTED_SESSIONS_SQL = """
        DELETE FROM quiz_sessions
        WHERE submitted_at IS NOT NULL
          AND submitted_at < CURRENT_TIMESTAMP(6) - INTERVAL 7 DAY
        ORDER BY submitted_at, id
        LIMIT 500
        """;
    private static final String DELETE_ABANDONED_SESSIONS_SQL = """
        DELETE FROM quiz_sessions
        WHERE submitted_at IS NULL
          AND expires_at < CURRENT_TIMESTAMP(6) - INTERVAL 7 DAY
        ORDER BY expires_at, id
        LIMIT 500
        """;

    private final JdbcTemplate jdbc;

    public ExpiredQuizSessionReconciler(JdbcTemplate jdbc) {
        this.jdbc = jdbc;
    }

    @Scheduled(fixedDelay = 300_000L)
    public void removeExpiredSessions() {
        jdbc.update(DELETE_SUBMITTED_SESSIONS_SQL);
        jdbc.update(DELETE_ABANDONED_SESSIONS_SQL);
    }
}
