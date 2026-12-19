package com.backendatlas.learning;

import org.junit.jupiter.api.Test;
import org.mockito.ArgumentCaptor;
import org.springframework.jdbc.core.JdbcTemplate;

import java.util.List;

import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.verify;

class ExpiredQuizSessionReconcilerTest {
    @Test
    void removesSubmittedAndAbandonedSessionsInSeparateIndexedBatches() {
        JdbcTemplate jdbc = mock(JdbcTemplate.class);
        ExpiredQuizSessionReconciler reconciler = new ExpiredQuizSessionReconciler(jdbc);

        reconciler.removeExpiredSessions();

        ArgumentCaptor<String> sql = ArgumentCaptor.forClass(String.class);
        verify(jdbc, org.mockito.Mockito.times(2)).update(sql.capture());
        List<String> statements = sql.getAllValues();
        assertTrue(statements.get(0).contains("submitted_at IS NOT NULL"));
        assertTrue(statements.get(0).contains("submitted_at < CURRENT_TIMESTAMP(6) - INTERVAL 7 DAY"));
        assertTrue(statements.get(0).contains("LIMIT 500"));
        assertTrue(statements.get(1).contains("submitted_at IS NULL"));
        assertTrue(statements.get(1).contains("expires_at < CURRENT_TIMESTAMP(6) - INTERVAL 7 DAY"));
        assertTrue(statements.get(1).contains("LIMIT 500"));
    }
}
