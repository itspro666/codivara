package com.backendatlas.learning;

import tools.jackson.databind.ObjectMapper;
import org.junit.jupiter.api.Test;

import java.time.LocalDateTime;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.*;

class OutboxQuizEventPublisherTest {
    @Test
    void persistsStableEventEnvelopeForTransactionalDelivery() throws Exception {
        QuizEventOutboxRepository repository = mock(QuizEventOutboxRepository.class);
        ObjectMapper mapper = mock(ObjectMapper.class);
        QuizCompletedEvent event = new QuizCompletedEvent(91L, 42L, 7L, 10, 8, 80.0,
                java.time.Instant.parse("2026-12-09T12:00:00Z"));
        when(mapper.writeValueAsString(event)).thenReturn("{\"attemptId\":91}");

        new OutboxQuizEventPublisher(repository, mapper).publish(event);

        var captor = org.mockito.ArgumentCaptor.forClass(QuizEventOutbox.class);
        verify(repository).save(captor.capture());
        QuizEventOutbox saved = captor.getValue();
        assertNotNull(saved.getEventId());
        assertEquals(36, saved.getEventId().length());
        assertEquals("QUIZ_COMPLETED", saved.getEventType());
        assertEquals(91L, saved.getAggregateId());
        assertEquals("{\"attemptId\":91}", saved.getPayload());
        assertEquals(0, saved.getAttempts());
        assertNotNull(saved.getCreatedAt());
    }

    @Test
    void failsTheQuizTransactionWhenEventCannotBeSerialized() throws Exception {
        QuizEventOutboxRepository repository = mock(QuizEventOutboxRepository.class);
        ObjectMapper mapper = mock(ObjectMapper.class);
        QuizCompletedEvent event = new QuizCompletedEvent(91L, 42L, null, 10, 8, 80.0,
                java.time.Instant.now());
        when(mapper.writeValueAsString(event)).thenThrow(new IllegalStateException("serialization failure"));

        assertThrows(IllegalStateException.class,
                () -> new OutboxQuizEventPublisher(repository, mapper).publish(event));
        verify(repository, never()).save(any());
    }

    @Test
    void retriesWithCappedExponentialBackoffAndNeverPersistsExceptionMessages() {
        QuizEventOutbox row = new QuizEventOutbox("event-1", "QUIZ_COMPLETED", 91L,
                "{\"attemptId\":91}", LocalDateTime.parse("2026-12-09T12:00:00"));
        row.markFailed(LocalDateTime.parse("2026-12-09T12:00:00"),
                new IllegalStateException("secret payload must not be copied"));
        assertEquals(1, row.getAttempts());
        assertEquals(LocalDateTime.parse("2026-12-09T12:00:05"), row.getNextAttemptAt());
        assertEquals("IllegalStateException", row.getLastError());
        for (int attempt = 1; attempt < 12; attempt++) {
            row.markFailed(LocalDateTime.parse("2026-12-09T12:00:00"), new IllegalStateException("ignored"));
        }
        assertEquals(12, row.getAttempts());
        assertEquals(LocalDateTime.parse("2026-12-09T12:15:00"), row.getNextAttemptAt());
        row.markPublished(LocalDateTime.parse("2026-12-09T12:30:00"));
        assertNull(row.getLastError());
    }

    @Test
    void exposesPendingCountAndOldestPendingAgeMetrics() {
        QuizEventOutboxRepository repository = mock(QuizEventOutboxRepository.class);
        io.micrometer.core.instrument.simple.SimpleMeterRegistry registry =
                new io.micrometer.core.instrument.simple.SimpleMeterRegistry();
        when(repository.countByPublishedAtIsNull()).thenReturn(3L);
        when(repository.findOldestPendingCreatedAt()).thenReturn(
                java.util.Optional.of(LocalDateTime.now().minusSeconds(42)));

        new QuizEventOutboxMetrics(repository, registry);

        assertEquals(3.0, registry.get("codivara.quiz.outbox.pending").gauge().value());
        double age = registry.get("codivara.quiz.outbox.oldest.pending.seconds").gauge().value();
        assertTrue(age >= 41.0 && age <= 43.0, "oldest pending event age should be observable");
    }


    @Test
    void requiresAnExistingQuizTransactionForAtomicOutboxPersistence() throws Exception {
        var annotation = OutboxQuizEventPublisher.class
                .getMethod("publish", QuizCompletedEvent.class)
                .getAnnotation(org.springframework.transaction.annotation.Transactional.class);
        assertNotNull(annotation);
        assertEquals(org.springframework.transaction.annotation.Propagation.MANDATORY, annotation.propagation());
    }

}
