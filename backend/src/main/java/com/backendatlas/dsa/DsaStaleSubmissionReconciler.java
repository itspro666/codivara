package com.backendatlas.dsa;

import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.scheduling.annotation.Scheduled;
import org.springframework.stereotype.Component;

/**
 * Reconciles reservations abandoned by an API process crash or forced shutdown.
 * A normal runner request has a strict one-minute HTTP deadline, so ten minutes
 * leaves ample room for scheduling pauses and transient database contention.
 */
@Component
public class DsaStaleSubmissionReconciler {
    private static final String STALE_SUBMISSION_SQL = """
        UPDATE dsa_code_submissions
        SET verdict='RUNNER_ERROR',
            compiler_message='Execution did not complete. Please submit your solution again.',
            finished_at=CURRENT_TIMESTAMP(6)
        WHERE verdict='RUNNING'
          AND finished_at IS NULL
          AND submitted_at < CURRENT_TIMESTAMP(6) - INTERVAL 10 MINUTE
        """;

    private final JdbcTemplate jdbc;

    public DsaStaleSubmissionReconciler(JdbcTemplate jdbc) {
        this.jdbc = jdbc;
    }

    @Scheduled(fixedDelayString = "${codivara.dsa.judge.stale-submission-sweep-ms:60000}")
    public void reconcileStaleSubmissions() {
        jdbc.update(STALE_SUBMISSION_SQL);
    }
}
