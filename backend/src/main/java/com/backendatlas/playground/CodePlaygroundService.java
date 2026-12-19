package com.backendatlas.playground;

import com.backendatlas.auth.AppUser;
import com.backendatlas.auth.CurrentUserService;
import com.backendatlas.dsa.DsaJudgeProperties;
import com.backendatlas.dsa.DsaRunnerClient;
import com.backendatlas.dsa.DsaRunnerClient.RunnerLimits;
import com.backendatlas.dsa.DsaRunnerClient.RunnerRequest;
import com.backendatlas.dsa.DsaRunnerClient.RunnerTestCase;
import com.backendatlas.playground.CodePlaygroundDtos.RunRequest;
import org.springframework.http.HttpStatus;
import org.springframework.stereotype.Service;
import org.springframework.web.server.ResponseStatusException;

import java.nio.charset.StandardCharsets;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.UUID;

/** Runs ad-hoc code in the same separately hosted gVisor runner used by the DSA judge. */
@Service
public class CodePlaygroundService {
    private static final Map<String, String> LANGUAGE_VERSIONS = Map.of(
        "python", "Python 3.12",
        "java", "Java 21",
        "cpp", "C++20",
        "javascript", "Node.js 22"
    );

    private final CurrentUserService currentUser;
    private final DsaJudgeProperties properties;
    private final DsaRunnerClient runner;
    private final CodePlaygroundQuotaService quota;

    public CodePlaygroundService(CurrentUserService currentUser, DsaJudgeProperties properties,
                                 DsaRunnerClient runner, CodePlaygroundQuotaService quota) {
        this.currentUser = currentUser;
        this.properties = properties;
        this.runner = runner;
        this.quota = quota;
    }

    public Map<String, Object> status() {
        // A configured URL/token is not enough: the runner must also confirm its
        // Kubernetes/gVisor deployment preflight before the UI enables Run.
        boolean available = properties.isRunnerConfigured() && runner.isReady();
        return Map.of(
            "available", available,
            "message", available
                ? "The isolated code runner is ready."
                : "The isolated code runner is not configured or not ready. Code execution remains disabled until its security preflight passes."
        );
    }

    public Map<String, Object> run(RunRequest request) {
        AppUser user = currentUser.requireUser();
        String language = request.language();
        if (!LANGUAGE_VERSIONS.containsKey(language)) {
            throw new ResponseStatusException(HttpStatus.BAD_REQUEST, "Unsupported programming language.");
        }
        byte[] sourceBytes = request.sourceCode().getBytes(StandardCharsets.UTF_8);
        byte[] stdinBytes = (request.stdin() == null ? "" : request.stdin()).getBytes(StandardCharsets.UTF_8);
        if (sourceBytes.length == 0 || sourceBytes.length > 32_768 || request.sourceCode().indexOf('\0') >= 0) {
            throw new ResponseStatusException(HttpStatus.BAD_REQUEST,
                "Source code must be non-empty, contain no NUL characters and fit within 32 KB.");
        }
        if (stdinBytes.length > 16_384 || (request.stdin() != null && request.stdin().indexOf('\0') >= 0)) {
            throw new ResponseStatusException(HttpStatus.BAD_REQUEST,
                "Standard input must contain no NUL characters and fit within 16 KB.");
        }
        if (!properties.isRunnerConfigured()) {
            throw new ResponseStatusException(HttpStatus.SERVICE_UNAVAILABLE,
                "The secure code playground is not configured in this deployment.");
        }

        // Confirm the runner preflight before charging a user's quota. The readiness
        // result is briefly cached by the runner client to avoid a probe on every request.
        if (!runner.isReady()) {
            throw new ResponseStatusException(HttpStatus.SERVICE_UNAVAILABLE,
                "The secure code runner is not ready. Your playground quota was not used.");
        }

        // Reserve before entering the external runner. No user source or stdin is recorded.
        quota.reserve(user.getId());
        int timeLimit = clamp(properties.getPlaygroundTimeLimitMs(), 100, 10_000);
        int memoryLimit = clamp(properties.getPlaygroundMemoryLimitMb(), 32, 256);
        int outputLimit = clamp(properties.getPlaygroundOutputLimitBytes(), 256, 16_384);
        int compileTimeout = clamp(properties.getPlaygroundCompileTimeoutMs(), 500, 30_000);
        RunnerRequest payload = new RunnerRequest(UUID.randomUUID().toString(), language,
            LANGUAGE_VERSIONS.get(language), request.sourceCode(),
            List.of(new RunnerTestCase(1L, request.stdin() == null ? "" : request.stdin())),
            new RunnerLimits(timeLimit, memoryLimit, outputLimit, compileTimeout));

        DsaRunnerClient.RunnerResponse execution;
        try {
            execution = runner.execute(payload);
        } catch (DsaRunnerClient.RunnerUnavailableException ex) {
            throw new ResponseStatusException(HttpStatus.SERVICE_UNAVAILABLE,
                "The secure code runner is temporarily unavailable. Please retry.");
        }
        if ("COMPILE_ERROR".equals(execution.compileStatus())) {
            return Map.of(
                "status", "COMPILE_ERROR",
                "message", "Compilation failed. Review the selected language and source syntax, then try again.",
                "stdout", "",
                "stderr", "",
                "executionTimeMs", 0,
                "memoryMb", 0
            );
        }
        if (!"SUCCESS".equals(execution.compileStatus()) || execution.results() == null || execution.results().size() != 1) {
            throw invalidRunnerResult();
        }
        DsaRunnerClient.RunnerTestResult result = execution.results().getFirst();
        if (result == null || result.testCaseId() != 1L || result.status() == null ||
            result.executionTimeMs() == null || result.memoryMb() == null ||
            result.executionTimeMs() < 0 || result.executionTimeMs() > 60_000 ||
            result.memoryMb() < 0 || result.memoryMb() > 4096) {
            throw invalidRunnerResult();
        }

        String runnerStatus = result.status().toUpperCase(java.util.Locale.ROOT);
        String status = switch (runnerStatus) {
            case "COMPLETED" -> {
                if (result.stdout() == null || result.exitCode() == null) throw invalidRunnerResult();
                if (result.exitCode() != 0) yield "RUNTIME_ERROR";
                if (result.executionTimeMs() > timeLimit) yield "TIME_LIMIT_EXCEEDED";
                if (result.memoryMb() > memoryLimit) yield "MEMORY_LIMIT_EXCEEDED";
                if (result.stdout().getBytes(StandardCharsets.UTF_8).length > outputLimit ||
                    (result.stderr() != null && result.stderr().getBytes(StandardCharsets.UTF_8).length > outputLimit)) {
                    yield "OUTPUT_LIMIT_EXCEEDED";
                }
                yield "SUCCESS";
            }
            case "TIME_LIMIT_EXCEEDED" -> "TIME_LIMIT_EXCEEDED";
            case "MEMORY_LIMIT_EXCEEDED" -> "MEMORY_LIMIT_EXCEEDED";
            case "OUTPUT_LIMIT_EXCEEDED" -> "OUTPUT_LIMIT_EXCEEDED";
            case "RUNTIME_ERROR" -> "RUNTIME_ERROR";
            default -> throw invalidRunnerResult();
        };
        Map<String, Object> response = new LinkedHashMap<>();
        response.put("status", status);
        response.put("message", statusMessage(status));
        response.put("stdout", safeOutput(result.stdout(), outputLimit));
        response.put("stderr", safeOutput(result.stderr(), outputLimit));
        response.put("exitCode", result.exitCode());
        response.put("executionTimeMs", result.executionTimeMs());
        response.put("memoryMb", result.memoryMb());
        return response;
    }

    private ResponseStatusException invalidRunnerResult() {
        return new ResponseStatusException(HttpStatus.SERVICE_UNAVAILABLE,
            "The secure runner returned an incomplete or invalid result. Please retry.");
    }

    private String statusMessage(String status) {
        return switch (status) {
            case "SUCCESS" -> "Program finished successfully.";
            case "TIME_LIMIT_EXCEEDED" -> "Execution stopped because it exceeded the time limit.";
            case "MEMORY_LIMIT_EXCEEDED" -> "Execution stopped because it exceeded the memory limit.";
            case "OUTPUT_LIMIT_EXCEEDED" -> "Execution stopped because it produced too much output.";
            case "RUNTIME_ERROR" -> "The program exited with a runtime error. Check the error console.";
            default -> "Execution did not complete.";
        };
    }

    private String safeOutput(String value, int maxBytes) {
        if (value == null) return "";
        byte[] bytes = value.getBytes(StandardCharsets.UTF_8);
        if (bytes.length <= maxBytes) return value;
        int safeLength = Math.min(maxBytes, bytes.length);
        // Do not split a multibyte UTF-8 code point at the API response boundary.
        while (safeLength > 0 && safeLength < bytes.length && (bytes[safeLength] & 0xC0) == 0x80) {
            safeLength--;
        }
        return new String(bytes, 0, safeLength, StandardCharsets.UTF_8) + "\n[output truncated]";
    }

    private int clamp(int value, int min, int max) { return Math.max(min, Math.min(value, max)); }
}
