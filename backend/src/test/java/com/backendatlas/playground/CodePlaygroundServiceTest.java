package com.backendatlas.playground;

import com.backendatlas.auth.AppUser;
import com.backendatlas.auth.CurrentUserService;
import com.backendatlas.dsa.DsaJudgeProperties;
import com.backendatlas.dsa.DsaRunnerClient;
import com.backendatlas.dsa.DsaRunnerClient.RunnerResponse;
import com.backendatlas.dsa.DsaRunnerClient.RunnerTestResult;
import com.backendatlas.playground.CodePlaygroundDtos.RunRequest;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.web.server.ResponseStatusException;

import java.util.List;
import java.util.Map;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.*;

class CodePlaygroundServiceTest {
    private CurrentUserService currentUser;
    private DsaJudgeProperties properties;
    private DsaRunnerClient runner;
    private CodePlaygroundQuotaService quota;
    private CodePlaygroundService service;

    @BeforeEach
    void setUp() {
        currentUser = mock(CurrentUserService.class);
        AppUser user = mock(AppUser.class);
        when(user.getId()).thenReturn(42L);
        when(currentUser.requireUser()).thenReturn(user);
        properties = new DsaJudgeProperties();
        properties.setEnabled(true);
        properties.setRunnerUrl("https://runner.example.test");
        properties.setRunnerToken("test-runner-token-that-is-longer-than-32-bytes");
        runner = mock(DsaRunnerClient.class);
        when(runner.isReady()).thenReturn(true);
        quota = mock(CodePlaygroundQuotaService.class);
        service = new CodePlaygroundService(currentUser, properties, runner, quota);
    }

    @Test
    void runsSingleCustomInputThroughTheIsolatedRunnerWithoutCreatingDsaSubmission() {
        when(runner.execute(any())).thenReturn(new RunnerResponse("SUCCESS", "", List.of(
            new RunnerTestResult(1L, "COMPLETED", "Hello, learner!\n", "", 0, 12, 18))));

        Map<String, Object> response = service.run(new RunRequest("python", "print('Hello, learner!')", "Learner\n"));

        assertEquals("SUCCESS", response.get("status"));
        assertEquals("Hello, learner!\n", response.get("stdout"));
        assertEquals(12, response.get("executionTimeMs"));
        verify(quota).reserve(42L);
        var requestCaptor = org.mockito.ArgumentCaptor.forClass(DsaRunnerClient.RunnerRequest.class);
        verify(runner).execute(requestCaptor.capture());
        assertEquals("python", requestCaptor.getValue().language());
        assertEquals("Python 3.12", requestCaptor.getValue().languageVersion());
        assertEquals(1, requestCaptor.getValue().tests().size());
        assertEquals("Learner\n", requestCaptor.getValue().tests().getFirst().stdin());
        assertEquals(3000, requestCaptor.getValue().limits().timeLimitMs());
    }

    @Test
    void returnsGenericCompilerFailureWithoutExposingCompilerText() {
        when(runner.execute(any())).thenReturn(new RunnerResponse("COMPILE_ERROR", "private compiler detail", List.of()));
        Map<String, Object> response = service.run(new RunRequest("java", "public class Main {", ""));
        assertEquals("COMPILE_ERROR", response.get("status"));
        assertFalse(String.valueOf(response).contains("private compiler detail"));
        assertFalse(String.valueOf(response).contains("public class Main"));
    }

    @Test
    void rejectsNulAndOversizedUtf8InputBeforeUsingQuotaOrRunner() {
        assertThrows(ResponseStatusException.class,
            () -> service.run(new RunRequest("python", "print('\0')", "")));
        assertThrows(ResponseStatusException.class,
            () -> service.run(new RunRequest("python", "print(1)", "x".repeat(16_385))));
        verifyNoInteractions(quota, runner);
    }

    @Test
    void enforcesUtf8SourceByteLimitRatherThanOnlyCharacterCount() {
        String multibyteSource = "€".repeat(11_000);
        assertTrue(multibyteSource.length() < 32_768);
        assertTrue(multibyteSource.getBytes(java.nio.charset.StandardCharsets.UTF_8).length > 32_768);
        assertThrows(ResponseStatusException.class,
            () -> service.run(new RunRequest("python", multibyteSource, "")));
        verifyNoInteractions(quota, runner);
    }

    @Test
    void doesNotCallRunnerWhenSecureRunnerIsNotConfigured() {
        properties.setEnabled(false);
        assertThrows(ResponseStatusException.class,
            () -> service.run(new RunRequest("python", "print(1)", "")));
        verifyNoInteractions(quota, runner);
    }

    @Test
    void reportsActualRunnerReadinessWithoutExposingConfigurationDetails() {
        when(runner.isReady()).thenReturn(true);
        Map<String, Object> status = service.status();
        assertEquals(true, status.get("available"));
        verify(runner).isReady();

        when(runner.isReady()).thenReturn(false);
        Map<String, Object> notReady = service.status();
        assertEquals(false, notReady.get("available"));

        properties.setEnabled(false);
        Map<String, Object> unavailable = service.status();
        assertEquals(false, unavailable.get("available"));
        assertFalse(String.valueOf(unavailable).contains("runner-token"));
        verify(runner, times(2)).isReady();
    }

    @Test
    void mapsResourceLimitVerdictsForTheOutputConsole() {
        when(runner.execute(any())).thenReturn(new RunnerResponse("SUCCESS", "", List.of(
            new RunnerTestResult(1L, "TIME_LIMIT_EXCEEDED", "partial", "", null, 3000, 20))));
        Map<String, Object> response = service.run(new RunRequest("javascript", "while(true){}", ""));
        assertEquals("TIME_LIMIT_EXCEEDED", response.get("status"));
        assertEquals("partial", response.get("stdout"));
    }

    @Test
    void completedRunnerProcessWithNonZeroExitCodeIsNotReportedAsSuccess() {
        when(runner.execute(any())).thenReturn(new RunnerResponse("SUCCESS", "", List.of(
            new RunnerTestResult(1L, "COMPLETED", "partial output", "runtime diagnostic", 2, 12, 18))));

        Map<String, Object> response = service.run(new RunRequest("python", "raise SystemExit(2)", ""));

        assertEquals("RUNTIME_ERROR", response.get("status"));
        assertEquals("The program exited with a runtime error. Check the error console.", response.get("message"));
    }

    @Test
    void enforcesServerTimeLimitEvenWhenRunnerReportsCompleted() {
        when(runner.execute(any())).thenReturn(new RunnerResponse("SUCCESS", "", List.of(
            new RunnerTestResult(1L, "COMPLETED", "partial", "", 0, 3001, 20))));

        Map<String, Object> response = service.run(new RunRequest("python", "print(1)", ""));

        assertEquals("TIME_LIMIT_EXCEEDED", response.get("status"));
    }

    @Test
    void enforcesServerMemoryLimitEvenWhenRunnerReportsCompleted() {
        when(runner.execute(any())).thenReturn(new RunnerResponse("SUCCESS", "", List.of(
            new RunnerTestResult(1L, "COMPLETED", "partial", "", 0, 12, 129))));

        Map<String, Object> response = service.run(new RunRequest("python", "print(1)", ""));

        assertEquals("MEMORY_LIMIT_EXCEEDED", response.get("status"));
    }

    @Test
    void enforcesServerOutputLimitEvenWhenRunnerReportsCompleted() {
        when(runner.execute(any())).thenReturn(new RunnerResponse("SUCCESS", "", List.of(
            new RunnerTestResult(1L, "COMPLETED", "x".repeat(16_385), "", 0, 12, 18))));

        Map<String, Object> response = service.run(new RunRequest("python", "print('x')", ""));

        assertEquals("OUTPUT_LIMIT_EXCEEDED", response.get("status"));
        assertTrue(String.valueOf(response.get("stdout")).getBytes(java.nio.charset.StandardCharsets.UTF_8).length <= 16_384 + 32);
    }

    @Test
    void truncatesOversizedUtf8OutputWithoutSplittingUnicodeCodePoints() {
        String output = "a".repeat(16_383) + "€";
        when(runner.execute(any())).thenReturn(new RunnerResponse("SUCCESS", "", List.of(
            new RunnerTestResult(1L, "COMPLETED", output, "", 0, 12, 18))));

        Map<String, Object> response = service.run(new RunRequest("python", "print('x')", ""));

        String safe = String.valueOf(response.get("stdout"));
        assertEquals("OUTPUT_LIMIT_EXCEEDED", response.get("status"));
        assertTrue(safe.endsWith("[output truncated]"));
        assertFalse(safe.contains("\uFFFD"));
    }

    @Test
    void rejectsInvalidRunnerMetricsInsteadOfReturningUntrustedValues() {
        when(runner.execute(any())).thenReturn(new RunnerResponse("SUCCESS", "", List.of(
            new RunnerTestResult(1L, "COMPLETED", "ok", "", 0, -1, 18))));

        ResponseStatusException exception = assertThrows(ResponseStatusException.class,
            () -> service.run(new RunRequest("python", "print('ok')", "")));

        assertEquals(503, exception.getStatusCode().value());
    }

    @Test
    void rejectsCompletedRunnerResultWithoutStdoutOrExitCode() {
        when(runner.execute(any())).thenReturn(new RunnerResponse("SUCCESS", "", List.of(
            new RunnerTestResult(1L, "COMPLETED", null, "", null, 12, 18))));

        ResponseStatusException exception = assertThrows(ResponseStatusException.class,
            () -> service.run(new RunRequest("python", "print('ok')", "")));

        assertEquals(503, exception.getStatusCode().value());
    }
}
