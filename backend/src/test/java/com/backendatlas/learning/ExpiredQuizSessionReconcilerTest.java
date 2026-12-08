package com.backendatlas.learning;

import org.junit.jupiter.api.Test;
import org.springframework.jdbc.core.JdbcTemplate;

import static org.mockito.ArgumentMatchers.contains;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.verify;

class ExpiredQuizSessionReconcilerTest {
    @Test
    void deletesOnlySessionsPastTheSevenDayRecoveryWindowInBoundedBatches() {
        JdbcTemplate jdbc = mock(JdbcTemplate.class);
        ExpiredQuizSessionReconciler reconciler = new ExpiredQuizSessionReconciler(jdbc);

        reconciler.removeExpiredSessions();

        verify(jdbc).update(contains("DELETE FROM quiz_sessions"));
        verify(jdbc).update(contains("COALESCE(submitted_at, expires_at) < CURRENT_TIMESTAMP(6) - INTERVAL 7 DAY"));
        verify(jdbc).update(contains("LIMIT 500"));
    }
}
