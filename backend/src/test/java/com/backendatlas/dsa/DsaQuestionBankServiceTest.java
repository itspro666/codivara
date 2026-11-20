package com.backendatlas.dsa;

import com.backendatlas.auth.AppUser;
import com.backendatlas.auth.CurrentUserService;
import com.backendatlas.dsa.DsaQuestionBankService.BatchRequest;
import com.backendatlas.dsa.DsaQuestionBankService.Candidate;
import com.backendatlas.dsa.DsaQuestionBankService.ReviewRequest;
import com.fasterxml.jackson.databind.ObjectMapper;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.http.HttpStatus;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.web.server.ResponseStatusException;

import java.util.List;
import java.util.Map;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.*;
import static org.mockito.Mockito.*;

class DsaQuestionBankServiceTest {
    private JdbcTemplate jdbc;
    private CurrentUserService currentUser;
    private DsaQuestionBankService service;
    private AppUser admin;

    @BeforeEach
    void setUp() {
        jdbc = mock(JdbcTemplate.class);
        currentUser = mock(CurrentUserService.class);
        admin = mock(AppUser.class);
        when(admin.getId()).thenReturn(41L);
        when(currentUser.requireUser()).thenReturn(admin);
        service = new DsaQuestionBankService(jdbc, currentUser, new ObjectMapper());
    }

    @Test
    void normalizesPlatformPrefixesCaseAndPunctuation() {
        assertEquals(DsaQuestionBankService.normalizeTitle("LeetCode - Two Sum"),
            DsaQuestionBankService.normalizeTitle(" two   SUM!! "));
        assertEquals("two sum", DsaQuestionBankService.normalizeTitle("Codeforces: Two Sum"));
    }

    @Test
    void replayingBatchKeyReturnsOriginalResultWithoutWritingAgain() {
        when(jdbc.queryForList(contains("FROM dsa_problem_import_batches WHERE batch_key=?"), eq("batch-001")))
            .thenReturn(List.of(Map.of("id", 7L, "batchStatus", "DRY_RUN", "inputCount", 1)));

        Map<String, Object> result = service.dryRun(new BatchRequest("batch-001", "licensed source",
            List.of(new Candidate("Two Sum", "leetcode", "1", "https://example.com/1",
                "arrays", "EASY", "LINK_ONLY", null, null, null, null, null, null, null, null, null, null))));

        assertEquals(true, result.get("idempotentReplay"));
        verify(jdbc, never()).update(anyString(), any(Object[].class));
    }

    @Test
    void invalidFingerprintRejectsCandidateBeforeCandidateQueueInsert() {
        when(jdbc.queryForList(contains("FROM dsa_problem_import_batches WHERE batch_key=?"), eq("batch-002")))
            .thenReturn(List.of());

        ResponseStatusException error = assertThrows(ResponseStatusException.class, () ->
            service.dryRun(new BatchRequest("batch-002", "source", List.of(
                new Candidate("Broken fingerprint", "site", "x", "https://example.com/x",
                    "arrays", "EASY", "PENDING", null, null, null, null, null, null, null, null, null, "not-a-hash")
            ))));

        assertEquals(HttpStatus.BAD_REQUEST.value(), error.getStatusCode().value());
        verify(jdbc, never()).update(contains("INSERT INTO dsa_problem_duplicate_reviews"), any(Object[].class));
    }

    @Test
    void duplicateReviewDecisionIsBoundToAuthenticatedReviewerAndPendingState() {
        when(jdbc.update(contains("WHERE id=? AND review_status='PENDING'"),
            eq("CONFIRMED_DUPLICATE"), eq("Same input and algorithmic requirements."), eq(41L), eq(12L)))
            .thenReturn(1);

        service.review(12L, new ReviewRequest("CONFIRMED_DUPLICATE", "Same input and algorithmic requirements."));

        verify(jdbc).update(contains("reviewed_by=?"), eq("CONFIRMED_DUPLICATE"),
            eq("Same input and algorithmic requirements."), eq(41L), eq(12L));
    }

    @Test
    void reviewDecisionMustHaveMeaningfulNotes() {
        ResponseStatusException error = assertThrows(ResponseStatusException.class,
            () -> service.review(12L, new ReviewRequest("DISTINCT", "no")));

        assertEquals(HttpStatus.BAD_REQUEST.value(), error.getStatusCode().value());
        verify(jdbc, never()).update(anyString(), any(Object[].class));
    }

    @Test
    void licensedCandidateRequiresExplicitLicenseEvidence() {
        when(jdbc.queryForList(contains("FROM dsa_problem_import_batches WHERE batch_key=?"), eq("batch-003")))
            .thenReturn(List.of());

        ResponseStatusException error = assertThrows(ResponseStatusException.class, () ->
            service.dryRun(new BatchRequest("batch-003", "source", List.of(
                new Candidate("Licensed candidate", "site", "x", "https://example.com/x",
                    "arrays", "EASY", "LICENSED", null, null, null, null, null, null, null, null, null, null)
            ))));

        assertEquals(HttpStatus.BAD_REQUEST.value(), error.getStatusCode().value());
        verify(jdbc, never()).update(contains("INSERT INTO dsa_problem_duplicate_reviews"), any(Object[].class));
    }

    @Test
    void restrictedCandidateCannotPersistStatementFingerprint() {
        when(jdbc.queryForList(contains("FROM dsa_problem_import_batches WHERE batch_key=?"), eq("batch-004")))
            .thenReturn(List.of());

        ResponseStatusException error = assertThrows(ResponseStatusException.class, () ->
            service.dryRun(new BatchRequest("batch-004", "source", List.of(
                new Candidate("Restricted candidate", "site", "x", "https://example.com/x",
                    "arrays", "EASY", "RESTRICTED", null, null, null, null, null, null, null, null, null,
                    "a".repeat(64))
            ))));

        assertEquals(HttpStatus.BAD_REQUEST.value(), error.getStatusCode().value());
        verify(jdbc, never()).update(contains("INSERT INTO dsa_problem_duplicate_reviews"), any(Object[].class));
    }

    @Test
    void partialSemanticSignatureIsRejected() {
        when(jdbc.queryForList(contains("FROM dsa_problem_import_batches WHERE batch_key=?"), eq("batch-005")))
            .thenReturn(List.of());

        ResponseStatusException error = assertThrows(ResponseStatusException.class, () ->
            service.dryRun(new BatchRequest("batch-005", "source", List.of(
                new Candidate("Partial signature", "site", "x", "https://example.com/x",
                    "arrays", "EASY", "LINK_ONLY", null, null, null, null, null,
                    "two sum", null, null, null, null)
            ))));

        assertEquals(HttpStatus.BAD_REQUEST.value(), error.getStatusCode().value());
    }

    @Test
    void semanticSignatureRegistrationIsReviewedAndUnique() {
        when(jdbc.queryForObject(contains("SELECT COUNT(*) FROM dsa_exercises"), eq(Integer.class), eq(19L)))
            .thenReturn(1);
        when(jdbc.update(contains("INSERT INTO dsa_problem_semantic_signatures"),
            eq(19L), anyString(), anyString(), anyString(), anyString(), anyString(), eq(41L),
            eq("Compared intent, I/O, constraints and pattern."))).thenReturn(1);

        service.registerSemanticSignature(19L, new DsaQuestionBankService.SemanticSignatureRequest(
            "Find a pair summing to target", "Array of integers and target -> pair of indices",
            "One solution pair; input size up to 100000", "Hash map complement lookup",
            "Compared intent, I/O, constraints and pattern."
        ));

        verify(jdbc).update(contains("reviewed_by=?"), eq(19L), anyString(), anyString(),
            anyString(), anyString(), anyString(), eq(41L),
            eq("Compared intent, I/O, constraints and pattern."));
    }

    @Test
    void sourceIdentityRegistrationRequiresRightsEvidenceAndAuthenticatedReviewer() {
        when(jdbc.queryForObject(contains("SELECT COUNT(*) FROM dsa_exercises"), eq(Integer.class), eq(23L)))
            .thenReturn(1);
        when(jdbc.update(contains("INSERT INTO dsa_problem_identities"),
            eq(23L), eq("codivara-original"), eq("problem-23"), eq("https://codivara.dev/problems/23"),
            eq("USER_OWNED"), isNull(), isNull(), eq("Codivara"), eq("Original Codivara content."),
            eq("internal-authoring-record"), eq(41L), eq("Confirmed original ownership and provenance."))).thenReturn(1);

        service.registerSourceIdentity(23L, new DsaQuestionBankService.IdentityRequest(
            "codivara-original", "problem-23", "https://codivara.dev/problems/23",
            "USER_OWNED", null, null, "Codivara", "Original Codivara content.",
            "internal-authoring-record", "Confirmed original ownership and provenance."
        ));

        verify(jdbc).update(contains("reviewed_by"), eq(23L), eq("codivara-original"), eq("problem-23"),
            eq("https://codivara.dev/problems/23"), eq("USER_OWNED"), isNull(), isNull(),
            eq("Codivara"), eq("Original Codivara content."), eq("internal-authoring-record"), eq(41L), eq("Confirmed original ownership and provenance."));
    }

    @Test
    void sourceIdentityCannotBeRegisteredWithUnclearRights() {
        ResponseStatusException error = assertThrows(ResponseStatusException.class, () ->
            service.registerSourceIdentity(23L, new DsaQuestionBankService.IdentityRequest(
                "platform", "external-23", "https://example.com/23",
                "UNCLEAR", null, null, null, null, null,
                "Rights are not established for redistribution."
            )));

        assertEquals(HttpStatus.BAD_REQUEST.value(), error.getStatusCode().value());
        verify(jdbc, never()).update(contains("INSERT INTO dsa_problem_identities"), any(Object[].class));
    }

    @Test
    void unsupportedQueueStatusIsRejected() {
        ResponseStatusException error = assertThrows(ResponseStatusException.class,
            () -> service.reviewQueue("ALL", 500));

        assertEquals(HttpStatus.BAD_REQUEST.value(), error.getStatusCode().value());
        verify(jdbc, never()).queryForList(anyString(), any(Object[].class));
    }
}
