package com.backendatlas.dsa;

import com.backendatlas.auth.AppUser;
import com.backendatlas.auth.CurrentUserService;
import com.backendatlas.dsa.DsaJudgeDtos.ConfigRequest;
import com.backendatlas.dsa.DsaJudgeDtos.ConfigReviewRequest;
import com.backendatlas.dsa.DsaJudgeDtos.BulkTestCaseRequest;
import com.backendatlas.dsa.DsaJudgeDtos.SubmitRequest;
import com.backendatlas.dsa.DsaJudgeDtos.TestCaseRequest;
import com.fasterxml.jackson.core.type.TypeReference;
import com.fasterxml.jackson.databind.ObjectMapper;
import org.springframework.http.HttpStatus;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.transaction.PlatformTransactionManager;
import org.springframework.transaction.support.TransactionTemplate;
import org.springframework.web.server.ResponseStatusException;

import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.util.HexFormat;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Set;
import java.util.UUID;

@Service
public class DsaJudgeService {
    private static final Set<String> ALLOWED_LANGUAGES = Set.of("python", "java", "cpp", "javascript");
    private static final Map<String, String> LANGUAGE_VERSIONS = Map.of(
        "python", "Python 3.12",
        "java", "Java 21",
        "cpp", "C++20",
        "javascript", "Node.js 22"
    );
    private static final int MAX_TEST_CASES = 50;
    private static final int MAX_SOURCE_BYTES = 32 * 1024;
    private static final int MAX_OUTPUT_BYTES = 16 * 1024;

    private final JdbcTemplate jdbc;
    private final CurrentUserService currentUser;
    private final DsaJudgeProperties properties;
    private final DsaRunnerClient runner;
    private final DsaSubmissionReservationService reservation;
    private final ObjectMapper mapper;
    private final TransactionTemplate resultTransaction;

    public DsaJudgeService(JdbcTemplate jdbc, CurrentUserService currentUser, DsaJudgeProperties properties,
                           DsaRunnerClient runner, DsaSubmissionReservationService reservation, ObjectMapper mapper,
                           PlatformTransactionManager transactionManager) {
        this.jdbc = jdbc;
        this.currentUser = currentUser;
        this.properties = properties;
        this.runner = runner;
        this.reservation = reservation;
        this.mapper = mapper;
        this.resultTransaction = new TransactionTemplate(transactionManager);
    }

    public Map<String, Object> learnerConfig(long exerciseId) {
        Map<String, Object> exercise = publishedExercise(exerciseId);
        List<Map<String, Object>> configRows = jdbc.queryForList("""
            SELECT input_contract AS inputContract, output_contract AS outputContract,
                   supported_languages AS supportedLanguages, time_limit_ms AS timeLimitMs,
                   memory_limit_mb AS memoryLimitMb, status
            FROM dsa_exercise_judge_configs WHERE exercise_id=?
            """, exerciseId);
        Map<String, Object> response = new LinkedHashMap<>();
        response.put("exerciseId", exerciseId);
        response.put("runnerConfigured", properties.isRunnerConfigured());
        if (configRows.isEmpty() || !"READY".equals(configRows.getFirst().get("status"))) {
            response.put("enabled", false);
            response.put("message", "Online judging is being prepared for this exercise.");
            response.put("supportedLanguages", List.of());
            response.put("sampleCases", List.of());
            return response;
        }
        Map<String, Object> config = configRows.getFirst();
        boolean runnerReady = properties.isRunnerConfigured() && runner.isReady();
        response.put("runnerReady", runnerReady);
        response.put("enabled", runnerReady);
        response.put("message", runnerReady
            ? "Secure judge is ready."
            : "The secure runner is not configured or has not passed its readiness check.");
        response.put("inputContract", config.get("inputContract"));
        response.put("outputContract", config.get("outputContract"));
        response.put("supportedLanguages", parseLanguages(config.get("supportedLanguages")));
        response.put("timeLimitMs", config.get("timeLimitMs"));
        response.put("memoryLimitMb", config.get("memoryLimitMb"));
        response.put("sampleCases", jdbc.queryForList("""
            SELECT title, stdin_data AS stdin, expected_stdout AS expectedStdout
            FROM dsa_exercise_test_cases
            WHERE exercise_id=? AND status='APPROVED' AND is_hidden=FALSE
            ORDER BY sort_order, id
            """, exerciseId));
        // No hidden testcase titles, inputs, expected outputs or per-case outcomes are returned.
        return response;
    }

    public Map<String, Object> submit(long exerciseId, SubmitRequest request) {
        AppUser user = currentUser.requireUser();
        String language = request.language().toLowerCase(Locale.ROOT);
        if (!ALLOWED_LANGUAGES.contains(language)) badRequest("Unsupported language.");
        byte[] source = request.sourceCode().getBytes(StandardCharsets.UTF_8);
        if (source.length == 0 || source.length > MAX_SOURCE_BYTES || request.sourceCode().indexOf('\0') >= 0) {
            badRequest("Source code must be non-empty, contain no NUL characters and be at most 32 KB.");
        }
        if (!properties.isRunnerConfigured()) {
            throw new ResponseStatusException(HttpStatus.SERVICE_UNAVAILABLE, "The secure code runner is not configured. Submissions are temporarily unavailable.");
        }
        // Do not create a submission row or increment a learner's attempt count while
        // the isolated runner has failed its authenticated deployment readiness check.
        if (!runner.isReady()) {
            throw new ResponseStatusException(HttpStatus.SERVICE_UNAVAILABLE,
                "The secure code runner is not ready. Your submission was not reserved; please retry later.");
        }

        String publicId = UUID.randomUUID().toString();
        String digest = sha256(source);
        DsaSubmissionReservationService.Reservation reserved =
            reservation.reserve(user.getId(), exerciseId, publicId, language, digest);
        long internalId = reserved.submissionId();
        Map<String, Object> config = reserved.config();
        List<Map<String, Object>> cases = reserved.testCases();

        List<DsaRunnerClient.RunnerTestCase> runnerCases = cases.stream()
            .map(c -> new DsaRunnerClient.RunnerTestCase(((Number) c.get("id")).longValue(), String.valueOf(c.get("stdinData"))))
            .toList();
        int timeLimit = ((Number) config.get("timeLimitMs")).intValue();
        int memoryLimit = ((Number) config.get("memoryLimitMb")).intValue();
        DsaRunnerClient.RunnerRequest runnerRequest = new DsaRunnerClient.RunnerRequest(
            publicId, language, LANGUAGE_VERSIONS.get(language), request.sourceCode(), runnerCases,
            new DsaRunnerClient.RunnerLimits(timeLimit, memoryLimit, MAX_OUTPUT_BYTES, 10_000));

        DsaRunnerClient.RunnerResponse result;
        try {
            result = runner.execute(runnerRequest);
        } catch (DsaRunnerClient.RunnerUnavailableException ex) {
            jdbc.update("UPDATE dsa_code_submissions SET verdict='RUNNER_UNAVAILABLE', compiler_message=?, finished_at=CURRENT_TIMESTAMP(6) WHERE id=?",
                "The secure execution service is temporarily unavailable. Please try again later.", internalId);
            throw new ResponseStatusException(HttpStatus.SERVICE_UNAVAILABLE,
                "The secure code runner is temporarily unavailable. Your source was not retained; please retry.");
        } catch (RuntimeException ex) {
            // An unexpected adapter/runtime failure must not leave a reserved submission
            // permanently RUNNING or expose internal exception details to the learner.
            jdbc.update("UPDATE dsa_code_submissions SET verdict='RUNNER_ERROR', compiler_message=?, finished_at=CURRENT_TIMESTAMP(6) WHERE id=?",
                "The execution service failed unexpectedly. Please retry later.", internalId);
            throw new ResponseStatusException(HttpStatus.SERVICE_UNAVAILABLE,
                "The secure code runner failed unexpectedly. Your submission could not be completed; please retry.");
        }
        try {
            // Persist all per-case rows and the terminal submission state atomically.
            // A failed result write must not expose a partial set of visible test results.
            return resultTransaction.execute(status ->
                persistRunnerResult(internalId, publicId, cases, result, timeLimit, memoryLimit));
        } catch (RuntimeException ex) {
            // This update is deliberately outside the failed result transaction. If the
            // database is itself unavailable, the stale-submission reconciler is the
            // recovery path; never replace the learner-safe response with DB diagnostics.
            try {
                jdbc.update("UPDATE dsa_code_submissions SET verdict='RUNNER_ERROR', compiler_message=?, finished_at=CURRENT_TIMESTAMP(6) WHERE id=? AND verdict='RUNNING'",
                    "The execution result could not be saved safely. Please retry later.", internalId);
            } catch (RuntimeException recoveryFailure) {
                org.slf4j.LoggerFactory.getLogger(DsaJudgeService.class).warn(
                    "Could not finalize failed judge result persistence for submission id {}; stale reconciliation will retry.",
                    internalId, recoveryFailure);
            }
            throw new ResponseStatusException(HttpStatus.SERVICE_UNAVAILABLE,
                "The secure code runner result could not be saved. Please retry.");
        }
    }

    public Map<String, Object> submission(String publicId) {
        AppUser user = currentUser.requireUser();
        List<Map<String, Object>> rows = jdbc.queryForList("""
            SELECT s.public_id AS submissionId, s.exercise_id AS exerciseId, e.title AS exerciseTitle,
                   s.language_slug AS language, s.verdict, s.compiler_message AS compilerMessage,
                   s.visible_test_cases AS visibleTestCases, s.visible_passed_test_cases AS visiblePassedTestCases,
                   (s.total_test_cases > s.visible_test_cases) AS hasHiddenTests,
                   s.total_execution_time_ms AS executionTimeMs, s.peak_memory_mb AS peakMemoryMb,
                   s.submitted_at AS submittedAt, s.finished_at AS finishedAt
            FROM dsa_code_submissions s JOIN dsa_exercises e ON e.id=s.exercise_id
            WHERE s.public_id=? AND s.user_id=?
            """, publicId, user.getId());
        if (rows.isEmpty()) notFound("Submission not found.");
        // JdbcTemplate currently returns mutable maps, but callers/tests may supply immutable maps.
        // Copy before enriching the response so response assembly never depends on map mutability.
        Map<String, Object> submission = new LinkedHashMap<>(rows.getFirst());
        submission.put("visibleResults", jdbc.queryForList("""
            SELECT r.test_case_title AS title, r.verdict, r.execution_time_ms AS executionTimeMs,
                   r.memory_mb AS memoryMb, r.actual_stdout AS actualStdout,
                   r.failure_message AS failureMessage
            FROM dsa_code_submission_test_results r
            WHERE r.submission_id=(SELECT id FROM dsa_code_submissions WHERE public_id=? AND user_id=?)
              AND r.is_hidden=FALSE
            ORDER BY r.id
            """, publicId, user.getId()));
        return submission;
    }

    public List<Map<String, Object>> exerciseSubmissions(long exerciseId) {
        AppUser user = currentUser.requireUser();
        publishedExercise(exerciseId);
        return jdbc.queryForList("""
            SELECT public_id AS submissionId, language_slug AS language, verdict,
                   visible_test_cases AS visibleTestCases,
                   visible_passed_test_cases AS visiblePassedTestCases,
                   total_execution_time_ms AS executionTimeMs, submitted_at AS submittedAt
            FROM dsa_code_submissions
            WHERE exercise_id=? AND user_id=?
            ORDER BY submitted_at DESC, id DESC LIMIT 20
            """, exerciseId, user.getId());
    }

    public Map<String, Object> adminJudge(long exerciseId) {
        Map<String, Object> exercise = one("SELECT id,slug,title,status FROM dsa_exercises WHERE id=?", exerciseId);
        Map<String, Object> response = new LinkedHashMap<>();
        response.put("exercise", exercise);
        List<Map<String, Object>> config = jdbc.queryForList("""
            SELECT id,input_contract AS inputContract,output_contract AS outputContract,
                   supported_languages AS supportedLanguages,time_limit_ms AS timeLimitMs,
                   memory_limit_mb AS memoryLimitMb,status,review_notes AS reviewNotes,
                   reviewed_by AS reviewedBy,reviewed_at AS reviewedAt
            FROM dsa_exercise_judge_configs WHERE exercise_id=?
            """, exerciseId);
        response.put("config", config.isEmpty() ? null : config.getFirst());
        response.put("testCases", jdbc.queryForList("""
            SELECT id,title,stdin_data AS stdin,expected_stdout AS expectedStdout,
                   is_hidden AS hidden,sort_order AS sortOrder,status,
                   review_notes AS reviewNotes,reviewed_by AS reviewedBy,reviewed_at AS reviewedAt
            FROM dsa_exercise_test_cases WHERE exercise_id=? ORDER BY sort_order,id
            """, exerciseId));
        response.put("supportedLanguages", ALLOWED_LANGUAGES.stream().sorted().toList());
        return response;
    }

    @Transactional
    public Map<String, Object> saveConfig(long exerciseId, ConfigRequest request) {
        lockExercise(exerciseId);
        currentUser.requireUser();
        List<String> languages = request.supportedLanguages().stream().distinct().toList();
        if (languages.isEmpty() || languages.stream().anyMatch(value -> !ALLOWED_LANGUAGES.contains(value))) {
            badRequest("One or more configured languages are unsupported.");
        }
        String languageJson;
        try { languageJson = mapper.writeValueAsString(languages); }
        catch (Exception ex) { throw new IllegalStateException("Could not encode judge language configuration."); }
        jdbc.update("""
            INSERT INTO dsa_exercise_judge_configs
              (exercise_id,input_contract,output_contract,supported_languages,time_limit_ms,memory_limit_mb,status)
            VALUES(?,?,?,?,?,?,'DRAFT')
            ON DUPLICATE KEY UPDATE input_contract=VALUES(input_contract),output_contract=VALUES(output_contract),
              supported_languages=VALUES(supported_languages),time_limit_ms=VALUES(time_limit_ms),
              memory_limit_mb=VALUES(memory_limit_mb),status='DRAFT',review_notes=NULL,reviewed_by=NULL,reviewed_at=NULL
            """, exerciseId, request.inputContract().trim(), request.outputContract().trim(), languageJson,
            request.timeLimitMs(), request.memoryLimitMb());
        // An I/O contract change invalidates every testcase review made against the old contract.
        jdbc.update("""
            UPDATE dsa_exercise_test_cases SET status='DRAFT',review_notes=NULL,reviewed_by=NULL,reviewed_at=NULL
            WHERE exercise_id=?
            """, exerciseId);
        return adminJudge(exerciseId);
    }

    @Transactional
    public Map<String, Object> createTestCase(long exerciseId, TestCaseRequest request) {
        lockExercise(exerciseId);
        Integer existingCases = jdbc.queryForObject("SELECT COUNT(*) FROM dsa_exercise_test_cases WHERE exercise_id=?",
            Integer.class, exerciseId);
        if (existingCases != null && existingCases >= MAX_TEST_CASES) {
            throw new ResponseStatusException(HttpStatus.CONFLICT, "An exercise can have at most 50 judge testcases.");
        }
        int size = request.stdin().getBytes(StandardCharsets.UTF_8).length + request.expectedStdout().getBytes(StandardCharsets.UTF_8).length;
        if (size > MAX_OUTPUT_BYTES) badRequest("Combined testcase input and expected output must not exceed 16 KB.");
        jdbc.update("""
            INSERT INTO dsa_exercise_test_cases(exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
            VALUES(?,?,?,?,?,?,'DRAFT')
            """, exerciseId, request.title().trim(), request.stdin(), request.expectedStdout(), request.hidden(), request.sortOrder());
        Long id = jdbc.queryForObject("SELECT LAST_INSERT_ID()", Long.class);
        invalidateConfigApproval(exerciseId);
        return one("""
            SELECT id,title,stdin_data AS stdin,expected_stdout AS expectedStdout,is_hidden AS hidden,
                   sort_order AS sortOrder,status FROM dsa_exercise_test_cases WHERE id=?
            """, id);
    }

    @Transactional
    public Map<String, Object> bulkImportTestCases(long exerciseId, BulkTestCaseRequest request) {
        lockExercise(exerciseId);
        List<TestCaseRequest> drafts = request.testCases();
        if (drafts == null || drafts.isEmpty() || drafts.size() > MAX_TEST_CASES) {
            badRequest("Import between 1 and 50 draft testcases.");
        }
        Integer existingCases = jdbc.queryForObject(
            "SELECT COUNT(*) FROM dsa_exercise_test_cases WHERE exercise_id=?", Integer.class, exerciseId);
        int existing = existingCases == null ? 0 : existingCases;
        if (existing + drafts.size() > MAX_TEST_CASES) {
            throw new ResponseStatusException(HttpStatus.CONFLICT,
                "Import would exceed the 50-testcase limit for this exercise.");
        }
        int totalBytes = 0;
        for (TestCaseRequest draft : drafts) {
            int caseBytes = draft.stdin().getBytes(StandardCharsets.UTF_8).length
                + draft.expectedStdout().getBytes(StandardCharsets.UTF_8).length;
            if (caseBytes > MAX_OUTPUT_BYTES) {
                badRequest("Each testcase input and expected output must fit within 16 KB combined.");
            }
            totalBytes += caseBytes;
            if (totalBytes > 256 * 1024) {
                badRequest("A bulk import cannot exceed 256 KB of testcase data.");
            }
        }
        for (TestCaseRequest draft : drafts) {
            jdbc.update("""
                INSERT INTO dsa_exercise_test_cases
                  (exercise_id,title,stdin_data,expected_stdout,is_hidden,sort_order,status)
                VALUES(?,?,?,?,?,?,'DRAFT')
                """, exerciseId, draft.title().trim(), draft.stdin(), draft.expectedStdout(),
                draft.hidden(), draft.sortOrder());
        }
        // Bulk imports are authoring convenience only: every row remains DRAFT and any
        // previous judge approval is invalidated. No imported case can reach learners.
        invalidateConfigApproval(exerciseId);
        return adminJudge(exerciseId);
    }

    @Transactional
    public Map<String, Object> updateTestCase(long exerciseId, long testCaseId, TestCaseRequest request) {
        lockExercise(exerciseId);
        int size = request.stdin().getBytes(StandardCharsets.UTF_8).length + request.expectedStdout().getBytes(StandardCharsets.UTF_8).length;
        if (size > MAX_OUTPUT_BYTES) badRequest("Combined testcase input and expected output must not exceed 16 KB.");
        int updated = jdbc.update("""
            UPDATE dsa_exercise_test_cases
            SET title=?,stdin_data=?,expected_stdout=?,is_hidden=?,sort_order=?,status='DRAFT',
                review_notes=NULL,reviewed_by=NULL,reviewed_at=NULL
            WHERE id=? AND exercise_id=?
            """, request.title().trim(), request.stdin(), request.expectedStdout(), request.hidden(), request.sortOrder(), testCaseId, exerciseId);
        if (updated == 0) {
            Integer exists = jdbc.queryForObject("SELECT COUNT(*) FROM dsa_exercise_test_cases WHERE id=? AND exercise_id=?",
                Integer.class, testCaseId, exerciseId);
            if (exists == null || exists != 1) notFound("Testcase not found for this exercise.");
        }
        invalidateConfigApproval(exerciseId);
        return adminJudge(exerciseId);
    }

    @Transactional
    public void reviewTestCase(long exerciseId, long testCaseId, String decision, String reviewNotes) {
        lockExercise(exerciseId);
        AppUser reviewer = currentUser.requireUser();
        String status = "APPROVE".equals(decision) ? "APPROVED" : "REJECTED";
        int updated = jdbc.update("""
            UPDATE dsa_exercise_test_cases SET status=?,review_notes=?,reviewed_by=?,reviewed_at=CURRENT_TIMESTAMP(6)
            WHERE id=? AND exercise_id=?
            """, status, reviewNotes.trim(), reviewer.getId(), testCaseId, exerciseId);
        if (updated == 0) {
            Integer exists = jdbc.queryForObject("SELECT COUNT(*) FROM dsa_exercise_test_cases WHERE id=? AND exercise_id=?",
                Integer.class, testCaseId, exerciseId);
            if (exists == null || exists != 1) notFound("Testcase not found for this exercise.");
        }
        invalidateConfigApproval(exerciseId);
    }

    @Transactional
    public Map<String, Object> reviewConfig(long exerciseId, ConfigReviewRequest request) {
        lockExercise(exerciseId);
        AppUser reviewer = currentUser.requireUser();
        String decision = request.decision();
        if ("READY".equals(decision)) {
            Map<String, Object> counts = jdbc.queryForMap("""
                SELECT COUNT(*) AS total,
                       COALESCE(SUM(CASE WHEN is_hidden=TRUE THEN 1 ELSE 0 END),0) AS hiddenCount,
                       COALESCE(SUM(CASE WHEN is_hidden=FALSE THEN 1 ELSE 0 END),0) AS visibleCount
                FROM dsa_exercise_test_cases WHERE exercise_id=? AND status='APPROVED'
                """, exerciseId);
            int total = ((Number) counts.get("total")).intValue();
            int hidden = ((Number) counts.get("hiddenCount")).intValue();
            int visible = ((Number) counts.get("visibleCount")).intValue();
            if (total < 3 || total > MAX_TEST_CASES || hidden < 1 || visible < 1) {
                throw new ResponseStatusException(HttpStatus.CONFLICT,
                    "A judge config needs at least three approved cases, including visible and hidden cases.");
            }
        }
        int updated = jdbc.update("""
            UPDATE dsa_exercise_judge_configs SET status=?,review_notes=?,reviewed_by=?,reviewed_at=CURRENT_TIMESTAMP(6)
            WHERE exercise_id=?
            """, decision, request.reviewNotes().trim(), reviewer.getId(), exerciseId);
        if (updated == 0) {
            Integer exists = jdbc.queryForObject("SELECT COUNT(*) FROM dsa_exercise_judge_configs WHERE exercise_id=?",
                Integer.class, exerciseId);
            if (exists == null || exists != 1) notFound("Judge configuration not found.");
        }
        return adminJudge(exerciseId);
    }

    private Map<String, Object> persistRunnerResult(long submissionId, String publicId, List<Map<String, Object>> cases,
                                                      DsaRunnerClient.RunnerResponse response, int timeLimit, int memoryLimit) {
        String compileStatus = response.compileStatus().toUpperCase(Locale.ROOT);
        if ("COMPILE_ERROR".equals(compileStatus)) {
            // Do not retain compiler text: some toolchains echo source excerpts in diagnostics.
            jdbc.update("UPDATE dsa_code_submissions SET verdict='COMPILE_ERROR',compiler_message=?,finished_at=CURRENT_TIMESTAMP(6) WHERE id=?",
                "Compilation failed. Review your code and try again.", submissionId);
            return submission(publicId);
        }
        if (!"SUCCESS".equals(compileStatus)) return markRunnerError(submissionId, publicId);

        Map<Long, DsaRunnerClient.RunnerTestResult> byTestId = new LinkedHashMap<>();
        for (DsaRunnerClient.RunnerTestResult item : response.results()) {
            if (item == null || item.testCaseId() <= 0 || byTestId.putIfAbsent(item.testCaseId(), item) != null) {
                return markRunnerError(submissionId, publicId);
            }
        }
        Set<Long> expectedIds = cases.stream().map(c -> ((Number) c.get("id")).longValue()).collect(java.util.stream.Collectors.toSet());
        if (!byTestId.keySet().equals(expectedIds)) return markRunnerError(submissionId, publicId);

        int passed = 0, visiblePassed = 0, totalTime = 0;
        double peakMemory = 0;
        String aggregate = "ACCEPTED";
        for (Map<String, Object> test : cases) {
            long caseId = ((Number) test.get("id")).longValue();
            boolean hidden = Boolean.TRUE.equals(test.get("hidden"));
            DsaRunnerClient.RunnerTestResult result = byTestId.get(caseId);
            if (result == null || result.status() == null || result.executionTimeMs() == null || result.memoryMb() == null ||
                result.executionTimeMs() < 0 || result.executionTimeMs() > 60_000 || result.memoryMb() < 0 || result.memoryMb() > 4096 ||
                ("COMPLETED".equalsIgnoreCase(result.status()) && result.stdout() == null)) {
                return markRunnerError(submissionId, publicId);
            }
            String runnerStatus = result.status().toUpperCase(Locale.ROOT);
            int time = boundedMetric(result.executionTimeMs(), 0, 60_000);
            int memory = boundedMetric(result.memoryMb(), 0, memoryLimit * 4);
            totalTime = Math.min(300_000, totalTime + time);
            peakMemory = Math.max(peakMemory, memory);
            String verdict;
            String failure = null;
            String actualOutput = null;
            if ("TIME_LIMIT_EXCEEDED".equals(runnerStatus) || time > timeLimit) {
                verdict = "TIME_LIMIT_EXCEEDED"; failure = "Time limit exceeded.";
                aggregate = preferVerdict(aggregate, verdict);
            } else if ("MEMORY_LIMIT_EXCEEDED".equals(runnerStatus) || memory > memoryLimit) {
                verdict = "MEMORY_LIMIT_EXCEEDED"; failure = "Memory limit exceeded.";
                aggregate = preferVerdict(aggregate, verdict);
            } else if ("OUTPUT_LIMIT_EXCEEDED".equals(runnerStatus)) {
                verdict = "OUTPUT_LIMIT_EXCEEDED"; failure = "Output limit exceeded.";
                aggregate = preferVerdict(aggregate, verdict);
            } else if (!"COMPLETED".equals(runnerStatus) || result.exitCode() == null || result.exitCode() != 0) {
                verdict = "RUNTIME_ERROR"; failure = "Program terminated before producing a valid result.";
                aggregate = preferVerdict(aggregate, verdict);
            } else {
                String stdout = result.stdout() == null ? "" : result.stdout();
                if (stdout.getBytes(StandardCharsets.UTF_8).length > MAX_OUTPUT_BYTES ||
                    (result.stderr() != null && result.stderr().getBytes(StandardCharsets.UTF_8).length > MAX_OUTPUT_BYTES)) {
                    verdict = "OUTPUT_LIMIT_EXCEEDED"; failure = "Output limit exceeded.";
                    aggregate = preferVerdict(aggregate, verdict);
                } else if (sameOutput(stdout, String.valueOf(test.get("expectedStdout")))) {
                    verdict = "ACCEPTED"; passed++;
                    if (!hidden) visiblePassed++;
                } else {
                    verdict = "WRONG_ANSWER"; failure = "Output did not match the expected result.";
                    aggregate = preferVerdict(aggregate, verdict);
                }
                if (!hidden) actualOutput = stdout;
            }
            // Hidden case output/error details are deliberately discarded.
            jdbc.update("""
                INSERT INTO dsa_code_submission_test_results(submission_id,test_case_id,test_case_title,verdict,execution_time_ms,memory_mb,actual_stdout,failure_message,is_hidden)
                VALUES(?,?,?,?,?,?,?,?,?)
                """, submissionId, caseId, String.valueOf(test.get("title")), verdict, time, (double) memory,
                hidden ? null : actualOutput, hidden ? null : failure, hidden);
        }
        jdbc.update("""
            UPDATE dsa_code_submissions SET verdict=?,passed_test_cases=?,visible_passed_test_cases=?,
                total_execution_time_ms=?,peak_memory_mb=?,finished_at=CURRENT_TIMESTAMP(6) WHERE id=?
            """, aggregate, passed, visiblePassed, totalTime, peakMemory, submissionId);
        return submission(publicId);
    }

    private Map<String, Object> markRunnerError(long id, String publicId) {
        jdbc.update("UPDATE dsa_code_submissions SET verdict='RUNNER_ERROR',compiler_message=?,finished_at=CURRENT_TIMESTAMP(6) WHERE id=?",
            "The execution service returned an incomplete or invalid result. Please retry later.", id);
        return submission(publicId);
    }





    private Map<String, Object> publishedExercise(long exerciseId) {
        List<Map<String, Object>> rows = jdbc.queryForList("SELECT id,slug,title FROM dsa_exercises WHERE id=? AND status='PUBLISHED'", exerciseId);
        if (rows.isEmpty()) notFound("Published exercise not found.");
        return rows.getFirst();
    }

    private void ensureExercise(long exerciseId) {
        Integer count = jdbc.queryForObject("SELECT COUNT(*) FROM dsa_exercises WHERE id=?", Integer.class, exerciseId);
        if (count == null || count != 1) notFound("Exercise not found.");
    }

    /** Serializes admin edits and reviews for an exercise so a concurrent review cannot reactivate stale data. */
    private void lockExercise(long exerciseId) {
        List<Long> ids = jdbc.query("SELECT id FROM dsa_exercises WHERE id=? FOR UPDATE",
            (rs, rowNum) -> rs.getLong(1), exerciseId);
        if (ids.isEmpty()) notFound("Exercise not found.");
    }

    private void invalidateConfigApproval(long exerciseId) {
        jdbc.update("UPDATE dsa_exercise_judge_configs SET status='DRAFT',reviewed_by=NULL,reviewed_at=NULL,review_notes=NULL WHERE exercise_id=?", exerciseId);
    }

    private List<String> parseLanguages(Object raw) {
        try {
            String json = raw instanceof byte[] bytes ? new String(bytes, StandardCharsets.UTF_8) : String.valueOf(raw);
            List<String> result = mapper.readValue(json, new TypeReference<>() {});
            return result.stream().filter(ALLOWED_LANGUAGES::contains).distinct().toList();
        } catch (Exception ex) { return List.of(); }
    }

    private boolean sameOutput(String actual, String expected) {
        return DsaOutputComparator.matches(actual, expected);
    }

    private String preferVerdict(String current, String incoming) {
        List<String> priority = List.of("TIME_LIMIT_EXCEEDED", "MEMORY_LIMIT_EXCEEDED", "OUTPUT_LIMIT_EXCEEDED", "RUNTIME_ERROR", "WRONG_ANSWER");
        if (current.equals("ACCEPTED")) return incoming;
        return priority.indexOf(incoming) < priority.indexOf(current) ? incoming : current;
    }

    private int boundedMetric(Integer value, int min, int max) {
        if (value == null) return min;
        return Math.max(min, Math.min(max, value));
    }


    private String sha256(byte[] value) {
        try { return HexFormat.of().formatHex(MessageDigest.getInstance("SHA-256").digest(value)); }
        catch (NoSuchAlgorithmException ex) { throw new IllegalStateException("SHA-256 is unavailable.", ex); }
    }

    private Map<String, Object> one(String sql, Object... args) {
        List<Map<String, Object>> rows = jdbc.queryForList(sql, args);
        if (rows.isEmpty()) notFound("Requested DSA resource was not found.");
        return rows.getFirst();
    }

    private void badRequest(String message) { throw new ResponseStatusException(HttpStatus.BAD_REQUEST, message); }
    private void notFound(String message) { throw new ResponseStatusException(HttpStatus.NOT_FOUND, message); }
}
