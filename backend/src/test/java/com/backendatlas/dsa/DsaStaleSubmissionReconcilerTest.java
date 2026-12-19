package com.backendatlas.dsa;

import org.junit.jupiter.api.Test;
import org.springframework.jdbc.core.JdbcTemplate;

import static org.mockito.ArgumentMatchers.argThat;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.verify;

class DsaStaleSubmissionReconcilerTest {
    @Test
    void onlyFinalizesRunningRowsOlderThanTenMinutes() {
        JdbcTemplate jdbc = mock(JdbcTemplate.class);
        DsaStaleSubmissionReconciler reconciler = new DsaStaleSubmissionReconciler(jdbc);

        reconciler.reconcileStaleSubmissions();

        verify(jdbc).update(org.mockito.ArgumentMatchers.<String>argThat(sql ->
            sql.contains("SET verdict='RUNNER_ERROR'")
                && sql.contains("finished_at=CURRENT_TIMESTAMP(6)")
                && sql.contains("WHERE verdict='RUNNING'")
                && sql.contains("finished_at IS NULL")
                && sql.contains("submitted_at < CURRENT_TIMESTAMP(6) - INTERVAL 10 MINUTE")
                && sql.contains("ORDER BY submitted_at, id")
                && sql.contains("LIMIT 500")));
    }
}
