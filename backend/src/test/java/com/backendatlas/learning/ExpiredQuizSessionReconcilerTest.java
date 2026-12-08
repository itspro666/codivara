package com.backendatlas.learning;

import org.junit.jupiter.api.Test;
import org.springframework.jdbc.core.JdbcTemplate;
import org.mockito.ArgumentCaptor;

import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.verify;

class ExpiredQuizSessionReconcilerTest {
    @Test
    void deletesOnlySessionsPastTheSevenDayRecoveryWindowInBoundedBatches() {
        JdbcTemplate jdbc = mock(JdbcTemplate.class);
        ExpiredQuizSessionReconciler reconciler = new ExpiredQuizSessionReconciler(jdbc);

        reconciler.removeExpiredSessions();

        ArgumentCaptor<String> sql = ArgumentCaptor.forClass(String.class);
        verify(jdbc).update(sql.capture());
        assertTrue(sql.getValue().contains("DELETE FROM quiz_sessions"));
        assertTrue(sql.getValue().contains("COALESCE(submitted_at, expires_at) < CURRENT_TIMESTAMP(6) - INTERVAL 7 DAY"));
        assertTrue(sql.getValue().contains("LIMIT 500"));
    }
}
