package com.backendatlas.dsa;

import com.backendatlas.auth.CurrentUserService;
import com.backendatlas.dsa.DsaJudgeDtos.BulkTestCaseRequest;
import com.backendatlas.dsa.DsaJudgeDtos.TestCaseRequest;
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

class DsaJudgeBulkImportServiceTest {
    private JdbcTemplate jdbc;
    private CurrentUserService currentUser;
    private DsaJudgeService service;

    @BeforeEach
    void setUp() {
        jdbc = mock(JdbcTemplate.class);
        currentUser = mock(CurrentUserService.class);
        service = new DsaJudgeService(jdbc, currentUser, new DsaJudgeProperties(),
            mock(DsaRunnerClient.class), mock(DsaSubmissionReservationService.class), new ObjectMapper());
        doReturn(List.of(17L)).when(jdbc).query(contains("SELECT id FROM dsa_exercises WHERE id=? FOR UPDATE"),
            any(RowMapper.class), eq(17L));
        when(jdbc.queryForObject(contains("SELECT COUNT(*) FROM dsa_exercise_test_cases"),
            eq(Integer.class), eq(17L))).thenReturn(0);
        when(jdbc.queryForList(contains("SELECT id,slug,title,status FROM dsa_exercises"), eq(17L)))
            .thenReturn(List.of(Map.of("id", 17L, "slug", "arrays-1", "title", "Array task", "status", "DRAFT")));
        when(jdbc.queryForList(contains("FROM dsa_exercise_judge_configs WHERE exercise_id=?"), eq(17L)))
            .thenReturn(List.of());
        when(jdbc.queryForList(contains("FROM dsa_exercise_test_cases WHERE exercise_id=? ORDER BY"), eq(17L)))
            .thenReturn(List.of());
    }

    @Test
    void importsValidCasesAsDraftAndInvalidatesExistingConfigurationApproval() {
        BulkTestCaseRequest batch = new BulkTestCaseRequest(List.of(
            new TestCaseRequest("visible second sample", "2\n", "2\n", false, 4),
            new TestCaseRequest("hidden regression", "0\n", "0\n", true, 5)
        ));

        Map<String, Object> response = service.bulkImportTestCases(17L, batch);

        assertEquals("arrays-1", ((Map<?, ?>) response.get("exercise")).get("slug"));
        org.mockito.ArgumentCaptor<Object[]> inserted = org.mockito.ArgumentCaptor.forClass(Object[].class);
        org.mockito.ArgumentCaptor<String> insertSql = org.mockito.ArgumentCaptor.forClass(String.class);
        verify(jdbc, times(2)).update(argThat(sql -> sql.contains("INSERT INTO dsa_exercise_test_cases")), inserted.capture());
        assertEquals("visible second sample", inserted.getAllValues().get(0)[1]);
        assertEquals("hidden regression", inserted.getAllValues().get(1)[1]);
        assertTrue(insertSql.getAllValues().stream().allMatch(sql -> sql.contains("VALUES(?,?,?,?,?,?,'DRAFT')")));
        verify(jdbc).update(contains("UPDATE dsa_exercise_judge_configs SET status='DRAFT'"), eq(17L));
    }

    @Test
    void rejectsAggregatePayloadAbove256KBeforeAnyInsert() {
        String input = "i".repeat(8_000);
        String output = "o".repeat(8_000);
        List<TestCaseRequest> cases = java.util.stream.IntStream.range(0, 17)
            .mapToObj(i -> new TestCaseRequest("bulk case " + i, input, output, true, i))
            .toList();

        ResponseStatusException exception = assertThrows(ResponseStatusException.class,
            () -> service.bulkImportTestCases(17L, new BulkTestCaseRequest(cases)));

        assertEquals(400, exception.getStatusCode().value());
        verify(jdbc, never()).update(contains("INSERT INTO dsa_exercise_test_cases"), any(Object[].class));
        verify(jdbc, never()).update(contains("UPDATE dsa_exercise_judge_configs SET status='DRAFT'"), any(Object[].class));
    }

    @Test
    void rejectsImportThatWouldExceedPerExerciseFiftyCaseCap() {
        when(jdbc.queryForObject(contains("SELECT COUNT(*) FROM dsa_exercise_test_cases"),
            eq(Integer.class), eq(17L))).thenReturn(45);
        List<TestCaseRequest> cases = java.util.stream.IntStream.range(0, 6)
            .mapToObj(i -> new TestCaseRequest("case " + i, "in", "out", false, i))
            .toList();

        ResponseStatusException exception = assertThrows(ResponseStatusException.class,
            () -> service.bulkImportTestCases(17L, new BulkTestCaseRequest(cases)));

        assertEquals(409, exception.getStatusCode().value());
        verify(jdbc, never()).update(contains("INSERT INTO dsa_exercise_test_cases"), any(Object[].class));
    }

    @Test
    void rejectsPerCaseInputAndExpectedOutputOver16KiB() {
        TestCaseRequest tooLarge = new TestCaseRequest("oversized pair", "i".repeat(8_300), "o".repeat(8_100), false, 1);

        ResponseStatusException exception = assertThrows(ResponseStatusException.class,
            () -> service.bulkImportTestCases(17L, new BulkTestCaseRequest(List.of(tooLarge))));

        assertEquals(400, exception.getStatusCode().value());
        verify(jdbc, never()).update(contains("INSERT INTO dsa_exercise_test_cases"), any(Object[].class));
    }
}
