package com.backendatlas.dsa;

import com.backendatlas.auth.AppUser;
import com.backendatlas.auth.CurrentUserService;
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

class DsaProblemAuthoringServiceTest {
    private JdbcTemplate jdbc;
    private CurrentUserService currentUser;
    private DsaProblemAuthoringService service;
    private AppUser admin;

    @BeforeEach
    void setUp() {
        jdbc = mock(JdbcTemplate.class);
        currentUser = mock(CurrentUserService.class);
        admin = mock(AppUser.class);
        when(admin.getId()).thenReturn(41L);
        when(currentUser.requireUser()).thenReturn(admin);
        service = new DsaProblemAuthoringService(jdbc, currentUser, new ObjectMapper());
    }

    private Map<String,Object> candidate(String rights, String decision, String match, Object matchedId) {
        java.util.Map<String,Object> row = new java.util.HashMap<>();
        row.put("id", 12L); row.put("candidateKey", "a".repeat(64)); row.put("title", "Original Array Task");
        row.put("topicSlug", "arrays"); row.put("difficulty", "MEDIUM"); row.put("rightsStatus", rights);
        row.put("matchReason", match); row.put("matchedExerciseId", matchedId); row.put("reviewStatus", decision);
        return row;
    }

    @Test
    void refusesCandidateUntilHumanDuplicateDecisionIsDistinct() {
        when(jdbc.queryForList(contains("FROM dsa_problem_duplicate_reviews WHERE id=? FOR UPDATE"), eq(12L)))
            .thenReturn(List.of(candidate("USER_OWNED", "PENDING", "NO_MATCH", null)));
        ResponseStatusException error = assertThrows(ResponseStatusException.class, () -> service.createDraft(12L));
        assertEquals(HttpStatus.CONFLICT.value(), error.getStatusCode().value());
        verify(jdbc, never()).update(contains("INSERT INTO dsa_problem_authoring_drafts"), any(Object[].class));
    }

    @Test
    void refusesLinkOnlyRightsEvenWhenCandidateIsDistinct() {
        when(jdbc.queryForList(contains("FROM dsa_problem_duplicate_reviews WHERE id=? FOR UPDATE"), eq(12L)))
            .thenReturn(List.of(candidate("LINK_ONLY", "DISTINCT", "NO_MATCH", null)));
        ResponseStatusException error = assertThrows(ResponseStatusException.class, () -> service.createDraft(12L));
        assertEquals(HttpStatus.FORBIDDEN.value(), error.getStatusCode().value());
        verify(jdbc, never()).update(contains("INSERT INTO dsa_problem_authoring_drafts"), any(Object[].class));
    }

    @Test
    void refusesCandidateWithPossibleMatchEvenIfMarkedDistinct() {
        when(jdbc.queryForList(contains("FROM dsa_problem_duplicate_reviews WHERE id=? FOR UPDATE"), eq(12L)))
            .thenReturn(List.of(candidate("USER_OWNED", "DISTINCT", "TITLE_MATCH", 99L)));
        ResponseStatusException error = assertThrows(ResponseStatusException.class, () -> service.createDraft(12L));
        assertEquals(HttpStatus.CONFLICT.value(), error.getStatusCode().value());
        verify(jdbc, never()).update(contains("INSERT INTO dsa_problem_authoring_drafts"), any(Object[].class));
    }

    @Test
    void rejectsReviewTransitionThatSkipsContentReview() {
        when(jdbc.queryForList(contains("SELECT id,authoring_status AS authoringStatus"), eq(8L)))
            .thenReturn(List.of(Map.of("id", 8L, "authoringStatus", "DRAFT")));
        ResponseStatusException error = assertThrows(ResponseStatusException.class,
            () -> service.review(8L, new DsaProblemAuthoringService.ReviewRequest("TEST_VERIFIED",
                "Reviewed all edge cases and adversarial test scenarios.")));
        assertEquals(HttpStatus.CONFLICT.value(), error.getStatusCode().value());
        verify(jdbc, never()).update(contains("tests_verified_by"), any(Object[].class));
    }

    @Test
    void rejectsReviewWithoutMeaningfulNotes() {
        when(jdbc.queryForList(contains("SELECT id,authoring_status AS authoringStatus"), eq(8L)))
            .thenReturn(List.of(Map.of("id", 8L, "authoringStatus", "DRAFT")));
        ResponseStatusException error = assertThrows(ResponseStatusException.class,
            () -> service.review(8L, new DsaProblemAuthoringService.ReviewRequest("CONTENT_REVIEWED", "looks good")));
        assertEquals(HttpStatus.BAD_REQUEST.value(), error.getStatusCode().value());
        verify(jdbc, never()).update(contains("content_reviewed_by"), any(Object[].class));
    }

    @Test
    void requiresAllFourLanguageAssetsForEveryAssetType() {
        var request = new DsaProblemAuthoringService.ContentRequest(
            "Array Pair", "MEDIUM", "Find a pair.", List.of(Map.of("text", "n <= 1000")),
            List.of(Map.of("input", "1 2", "output", "3"), Map.of("input", "4 5", "output", "9")),
            List.of("Use a map."), "Walk through the invariant.",
            Map.of("java", "class Main {}", "python", "print(1)", "cpp", "int main(){}", "javascript", "console.log(1)"),
            Map.of("java", "class Main {}", "python", "print(1)", "cpp", "int main(){}", "javascript", "console.log(1)"),
            Map.of("java", "[]", "python", "[]", "cpp", "[]"),
            List.of("arrays")
        );
        when(jdbc.queryForList(contains("SELECT id,authoring_status AS authoringStatus"), eq(8L)))
            .thenReturn(List.of(Map.of("id", 8L, "authoringStatus", "DRAFT")));
        ResponseStatusException error = assertThrows(ResponseStatusException.class, () -> service.saveContent(8L, request));
        assertEquals(HttpStatus.BAD_REQUEST.value(), error.getStatusCode().value());
        verify(jdbc, never()).update(contains("SET title=?"), any(Object[].class));
    }
}
