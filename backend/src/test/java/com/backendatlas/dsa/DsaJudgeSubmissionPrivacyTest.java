package com.backendatlas.dsa;

import com.backendatlas.auth.AppUser;
import com.backendatlas.auth.CurrentUserService;
import com.backendatlas.dsa.DsaJudgeDtos.SubmitRequest;
import com.fasterxml.jackson.databind.ObjectMapper;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.web.server.ResponseStatusException;

import java.util.List;
import java.util.Map;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.*;
import static org.mockito.Mockito.*;

class DsaJudgeSubmissionPrivacyTest {
    private JdbcTemplate jdbc;
    private CurrentUserService currentUser;
    private DsaJudgeProperties properties;
    private DsaRunnerClient runner;
    private DsaSubmissionReservationService reservation;
    private DsaJudgeService service;

    @BeforeEach
    void setUp() {
        jdbc = mock(JdbcTemplate.class);
        currentUser = mock(CurrentUserService.class);
        properties = new DsaJudgeProperties();
        properties.setEnabled(true);
        properties.setRunnerUrl("https://runner.example.test");
        properties.setRunnerToken("unit-test-runner-token-with-at-least-32-bytes");
        runner = mock(DsaRunnerClient.class);
        when(runner.isReady()).thenReturn(true);
        reservation = mock(DsaSubmissionReservationService.class);
        org.springframework.transaction.PlatformTransactionManager transactionManager =
            mock(org.springframework.transaction.PlatformTransactionManager.class);
        when(transactionManager.getTransaction(any())).thenReturn(mock(org.springframework.transaction.TransactionStatus.class));
        service = new DsaJudgeService(jdbc, currentUser, properties, runner, reservation,
            new ObjectMapper(), transactionManager);

        AppUser account = mock(AppUser.class);
        when(account.getId()).thenReturn(29L);
        when(currentUser.requireUser()).thenReturn(account);
    }

    @Test
    void hiddenCaseOutputAndFailureDetailsAreNeverPersistedOrReturned() {
        List<Map<String, Object>> testCases = List.of(
            testCase(41L, "Visible example", false, "42\n"),
            testCase(42L, "Private regression", true, "private expected\n")
        );
        when(reservation.reserve(eq(29L), eq(17L), anyString(), eq("python"), anyString()))
            .thenReturn(new DsaSubmissionReservationService.Reservation(
                101L, Map.of("timeLimitMs", 1000, "memoryLimitMb", 64), testCases));
        when(runner.execute(any())).thenReturn(new DsaRunnerClient.RunnerResponse("SUCCESS", "", List.of(
            result(41L, "COMPLETED", "42\n", "", 0),
            result(42L, "COMPLETED", "PRIVATE_ACTUAL_STDOUT\n", "PRIVATE_STDERR_DIAGNOSTIC", 0)
        )));
        when(jdbc.queryForList(contains("FROM dsa_code_submissions s"), anyString(), eq(29L)))
            .thenReturn(List.of(Map.of("submissionId", "public-submission", "verdict", "WRONG_ANSWER")));
        when(jdbc.queryForList(contains("FROM dsa_code_submission_test_results r"), anyString(), eq(29L)))
            .thenReturn(List.of(Map.of("title", "Visible example", "verdict", "ACCEPTED", "actualStdout", "42\n")));

        Map<String, Object> response = service.submit(17L, new SubmitRequest("python", "print(42)"));

        assertEquals("public-submission", response.get("submissionId"));
        @SuppressWarnings("unchecked")
        List<Map<String, Object>> visibleResults = (List<Map<String, Object>>) response.get("visibleResults");
        assertEquals(1, visibleResults.size());
        assertEquals("Visible example", visibleResults.getFirst().get("title"));
        assertFalse(response.toString().contains("PRIVATE_ACTUAL_STDOUT"));
        assertFalse(response.toString().contains("PRIVATE_STDERR_DIAGNOSTIC"));

        org.mockito.ArgumentCaptor<Object[]> rows = org.mockito.ArgumentCaptor.forClass(Object[].class);
        verify(jdbc, times(2)).update(contains("INSERT INTO dsa_code_submission_test_results"), rows.capture());
        Object[] hiddenRow = rows.getAllValues().stream()
            .filter(args -> Boolean.TRUE.equals(args[8]))
            .findFirst().orElseThrow();
        assertNull(hiddenRow[6], "hidden actual stdout must not be persisted");
        assertNull(hiddenRow[7], "hidden failure detail must not be persisted");
        assertEquals("Private regression", hiddenRow[2]);
        verify(jdbc).queryForList(argThat(sql -> sql.contains("r.is_hidden=FALSE")), anyString(), eq(29L));
    }

    @Test
    void compileDiagnosticsAreReplacedWithGenericTextBeforePersistence() {
        when(reservation.reserve(eq(29L), eq(17L), anyString(), eq("java"), anyString()))
            .thenReturn(new DsaSubmissionReservationService.Reservation(102L,
                Map.of("timeLimitMs", 1000, "memoryLimitMb", 64), List.of()));
        when(runner.execute(any())).thenReturn(new DsaRunnerClient.RunnerResponse(
            "COMPILE_ERROR", "PRIVATE_SOURCE_EXCERPT_FROM_COMPILER", List.of()));
        when(jdbc.queryForList(contains("FROM dsa_code_submissions s"), anyString(), eq(29L)))
            .thenReturn(List.of(Map.of("submissionId", "compile-failed", "verdict", "COMPILE_ERROR")));
        when(jdbc.queryForList(contains("FROM dsa_code_submission_test_results r"), anyString(), eq(29L)))
            .thenReturn(List.of());

        Map<String, Object> response = service.submit(17L, new SubmitRequest("java", "public class Main {}"));

        assertEquals("COMPILE_ERROR", response.get("verdict"));
        assertFalse(response.toString().contains("PRIVATE_SOURCE_EXCERPT_FROM_COMPILER"));
        verify(jdbc).update(contains("SET verdict='COMPILE_ERROR',compiler_message=?"),
            eq("Compilation failed. Review your code and try again."), eq(102L));
    }

    @Test
    void unexpectedRunnerFailureFinalizesReservedSubmissionWithoutLeakingDetails() {
        when(reservation.reserve(eq(29L), eq(17L), anyString(), eq("python"), anyString()))
            .thenReturn(new DsaSubmissionReservationService.Reservation(103L,
                Map.of("timeLimitMs", 1000, "memoryLimitMb", 64), List.of()));
        when(runner.execute(any())).thenThrow(new IllegalStateException("PRIVATE_RUNNER_TOKEN_OR_HOST"));

        ResponseStatusException exception = assertThrows(ResponseStatusException.class,
            () -> service.submit(17L, new SubmitRequest("python", "print(42)")));

        assertEquals(503, exception.getStatusCode().value());
        assertFalse(exception.getReason().contains("PRIVATE_RUNNER_TOKEN_OR_HOST"));
        verify(jdbc).update(contains("SET verdict='RUNNER_ERROR', compiler_message=?"),
            eq("The execution service failed unexpectedly. Please retry later."), eq(103L));
    }

    @Test
    void resultPersistenceFailureKeepsGenericResponseEvenWhenRecoveryWriteAlsoFails() {
        when(reservation.reserve(eq(29L), eq(17L), anyString(), eq("python"), anyString()))
            .thenReturn(new DsaSubmissionReservationService.Reservation(104L,
                Map.of("timeLimitMs", 1000, "memoryLimitMb", 64),
                List.of(testCase(43L, "Visible example", false, "42\\n"))));
        when(runner.execute(any())).thenReturn(new DsaRunnerClient.RunnerResponse("SUCCESS", "", List.of(
            result(43L, "COMPLETED", "42\\n", "", 0))));
        doThrow(new IllegalStateException("PRIVATE_DATABASE_DIAGNOSTIC"))
            .when(jdbc).update(contains("INSERT INTO dsa_code_submission_test_results"), any(Object[].class));
        doThrow(new IllegalStateException("PRIVATE_RECOVERY_DIAGNOSTIC"))
            .when(jdbc).update(contains("WHERE id=? AND verdict='RUNNING'"), any(Object[].class));

        ResponseStatusException exception = assertThrows(ResponseStatusException.class,
            () -> service.submit(17L, new SubmitRequest("python", "print(42)")));

        assertEquals(503, exception.getStatusCode().value());
        assertEquals("The secure code runner result could not be saved. Please retry.", exception.getReason());
        assertFalse(exception.getReason().contains("PRIVATE_"));
    }

    @Test
    void rejectsNulSourceBeforeReservingOrCallingExternalRunner() {
        ResponseStatusException exception = assertThrows(ResponseStatusException.class,
            () -> service.submit(17L, new SubmitRequest("python", "print('safe')\u0000print('bad')")));

        assertEquals(400, exception.getStatusCode().value());
        verifyNoInteractions(reservation, runner);
        verify(jdbc, never()).update(contains("INSERT INTO dsa_code_submission_test_results"), any(Object[].class));
    }

    private Map<String, Object> testCase(long id, String title, boolean hidden, String expected) {
        return Map.of("id", id, "title", title, "stdinData", "", "expectedStdout", expected, "hidden", hidden);
    }

    private DsaRunnerClient.RunnerTestResult result(long id, String status, String stdout, String stderr, int exitCode) {
        return new DsaRunnerClient.RunnerTestResult(id, status, stdout, stderr, exitCode, 12, 24);
    }
}
