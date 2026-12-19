package com.backendatlas.search;

import org.junit.jupiter.api.Test;
import org.springframework.jdbc.core.JdbcTemplate;

import java.util.List;

import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.Mockito.atLeastOnce;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

class SearchServiceTopicOwnershipTest {
    @Test
    void contentSearchScopesOptionalTopicsToTheirOwningLanguage() {
        JdbcTemplate jdbc = mock(JdbcTemplate.class);
        when(jdbc.queryForList(anyString())).thenReturn(List.of());
        when(jdbc.queryForList(anyString(), any(Object[].class))).thenReturn(List.of());

        new SearchService(jdbc).search("java", "ALL", 30);

        org.mockito.ArgumentCaptor<String> sql = org.mockito.ArgumentCaptor.forClass(String.class);
        verify(jdbc, atLeastOnce()).queryForList(sql.capture(), any(Object[].class));

        List<String> statements = sql.getAllValues();
        assertTrue(statements.stream().anyMatch(value ->
                value.contains("t.id=r.topic_id AND t.language_id=r.language_id")),
                "Reference search must join a topic through its owning language.");
        assertTrue(statements.stream().anyMatch(value ->
                value.contains("t.id=u.topic_id AND t.language_id=u.language_id")
                        && value.contains("u.topic_id IS NULL OR (t.id IS NOT NULL AND t.status='PUBLISHED')")),
                "Tutorial search must reject a topic from another language.");
        assertTrue(statements.stream().anyMatch(value ->
                value.contains("t.id=i.topic_id AND t.language_id=i.language_id")
                        && value.contains("i.topic_id IS NULL OR (t.id IS NOT NULL AND t.status='PUBLISHED')")),
                "Interview search must reject a topic from another language.");
    }
}
