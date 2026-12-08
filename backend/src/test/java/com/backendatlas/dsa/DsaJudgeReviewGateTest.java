package com.backendatlas.dsa;

import com.backendatlas.auth.AppUser;
import com.backendatlas.auth.CurrentUserService;
import com.backendatlas.dsa.DsaJudgeDtos.ConfigReviewRequest;
import com.fasterxml.jackson.databind.ObjectMapper;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.core.RowMapper;
import org.springframework.web.server.ResponseStatusException;

import java.util.List;
import java.util.Map;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.*;
import static org.mockito.Mockito.*;

class DsaJudgeReviewGateTest {
    private JdbcTemplate jdbc;
    private CurrentUserService currentUser;
    private DsaJudgeService service;

    @BeforeEach
    void setUp() {
        jdbc = mock(JdbcTemplate.class);
        currentUser = mock(CurrentUserService.class);
        DsaJudgeProperties properties = new DsaJudgeProperties();
        service = new DsaJudgeService(jdbc, currentUser, properties, mock(DsaRunnerClient.class),
            mock(DsaSubmissionReservationService.class), new ObjectMapper(), mock(org.springframework.transaction.PlatformTransactionManager.class));

        AppUser reviewer = mock(AppUser.class);
        when(reviewer.getId()).thenReturn(31L);
        when(currentUser.requireUser()).thenReturn(reviewer);
        doReturn(List.of(17L)).when(jdbc).query(
            contains("SELECT id FROM dsa_exercises WHERE id=? FOR UPDATE"), any(RowMapper.class), eq(17L));
    }

    @Test
    void readyRequiresAtLeastThreeApprovedCases() {
        when(jdbc.queryForMap(contains("COUNT(*) AS total"), eq(17L)))
            .thenReturn(Map.of("total", 2L, "hiddenCount", 1L, "visibleCount", 1L));

        ResponseStatusException error = assertThrows(ResponseStatusException.class,
            () -> service.reviewConfig(17L, readyRequest()));

        assertEquals(409, error.getStatusCode().value());
        verify(jdbc).queryForMap(argThat(sql -> sql.contains("status='APPROVED'") &&
            sql.contains("is_hidden=TRUE") && sql.contains("is_hidden=FALSE")), eq(17L));
        verify(jdbc, never()).update(contains("UPDATE dsa_exercise_judge_configs SET status=?"), any(Object[].class));
    }

    @Test
    void readyRequiresAtLeastOneApprovedHiddenCase() {
        when(jdbc.queryForMap(contains("COUNT(*) AS total"), eq(17L)))
            .thenReturn(Map.of("total", 3L, "hiddenCount", 0L, "visibleCount", 3L));

        ResponseStatusException error = assertThrows(ResponseStatusException.class,
            () -> service.reviewConfig(17L, readyRequest()));

        assertEquals(409, error.getStatusCode().value());
        verify(jdbc, never()).update(contains("UPDATE dsa_exercise_judge_configs SET status=?"), any(Object[].class));
    }

    @Test
    void readyRequiresAtLeastOneApprovedVisibleCase() {
        when(jdbc.queryForMap(contains("COUNT(*) AS total"), eq(17L)))
            .thenReturn(Map.of("total", 3L, "hiddenCount", 3L, "visibleCount", 0L));

        ResponseStatusException error = assertThrows(ResponseStatusException.class,
            () -> service.reviewConfig(17L, readyRequest()));

        assertEquals(409, error.getStatusCode().value());
        verify(jdbc, never()).update(contains("UPDATE dsa_exercise_judge_configs SET status=?"), any(Object[].class));
    }

    @Test
    void reviewingATestcaseInvalidatesPreviouslyReadyJudgeConfiguration() {
        when(jdbc.update(contains("UPDATE dsa_exercise_test_cases SET status=?"),
            eq("APPROVED"), eq("Reviewed against the contract."), eq(31L), eq(501L), eq(17L)))
            .thenReturn(1);
        when(jdbc.update(contains("UPDATE dsa_exercise_judge_configs SET status='DRAFT'"), eq(17L)))
            .thenReturn(1);

        service.reviewTestCase(17L, 501L, "APPROVE", "Reviewed against the contract.");

        verify(jdbc).update(contains("UPDATE dsa_exercise_test_cases SET status=?"),
            eq("APPROVED"), eq("Reviewed against the contract."), eq(31L), eq(501L), eq(17L));
        verify(jdbc).update(contains("UPDATE dsa_exercise_judge_configs SET status='DRAFT'"), eq(17L));
    }

    private ConfigReviewRequest readyRequest() {
        return new ConfigReviewRequest("READY", "Approved after independent testcase review.");
    }
}
