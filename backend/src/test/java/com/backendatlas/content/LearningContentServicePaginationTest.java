package com.backendatlas.content;

import org.junit.jupiter.api.Test;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.web.server.ResponseStatusException;

import java.util.List;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.mockito.ArgumentMatchers.*;
import static org.mockito.Mockito.*;

class LearningContentServicePaginationTest {
    private final JdbcTemplate jdbc = mock(JdbcTemplate.class);
    private final LearningContentService service = new LearningContentService(jdbc);

    @Test
    void referencesPageUsesBoundedDatabaseLimitAndReturnsPageMetadata() {
        when(jdbc.queryForObject(anyString(), eq(Long.class), any(Object[].class))).thenReturn(41L);
        when(jdbc.queryForList(anyString(), any(Object[].class))).thenReturn(List.of(java.util.Map.of("id", 1L)));

        var result = service.referencesPage("java", "collections", "map", 2, 20);

        assertEquals(2, result.get("page"));
        assertEquals(20, result.get("size"));
        assertEquals(41L, result.get("totalElements"));
        assertEquals(3, result.get("totalPages"));
        assertEquals(false, result.get("first"));
        assertEquals(true, result.get("last"));
        verify(jdbc).queryForList(argThat(sql -> sql.contains("LIMIT ? OFFSET ?")), any(Object[].class));
    }

    @Test
    void tutorialsPageRejectsOversizedPageBeforeQueryingDatabase() {
        assertThrows(ResponseStatusException.class,
                () -> service.tutorialsPage(null, null, null, null, 0, 101));
        verifyNoInteractions(jdbc);
    }

    @Test
    void interviewsPageRejectsNegativePageBeforeQueryingDatabase() {
        assertThrows(ResponseStatusException.class,
                () -> service.interviewsPage(null, null, null, null, -1, 20));
        verifyNoInteractions(jdbc);
    }

    @Test
    void paginatedSearchRejectsOverlongTermsBeforeQueryingDatabase() {
        String longTerm = "x".repeat(121);
        assertThrows(ResponseStatusException.class,
                () -> service.referencesPage(null, null, longTerm, 0, 20));
        verifyNoInteractions(jdbc);
    }
}
