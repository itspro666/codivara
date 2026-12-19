package com.backendatlas.learning;

import io.micrometer.core.instrument.Gauge;
import io.micrometer.core.instrument.MeterRegistry;
import org.springframework.stereotype.Component;

import java.time.Duration;
import java.time.LocalDateTime;

/** Low-cardinality gauges for monitoring the durable quiz-event delivery backlog. */
@Component
public class QuizEventOutboxMetrics {
    public QuizEventOutboxMetrics(QuizEventOutboxRepository repository, MeterRegistry registry) {
        Gauge.builder("codivara.quiz.outbox.pending", repository,
                QuizEventOutboxRepository::countByPublishedAtIsNull)
            .description("Number of quiz completion events awaiting Kafka delivery")
            .register(registry);
        Gauge.builder("codivara.quiz.outbox.oldest.pending.seconds", repository, source ->
                source.findOldestPendingCreatedAt()
                    .map(createdAt -> Math.max(0L, Duration.between(createdAt, LocalDateTime.now()).toSeconds()))
                    .orElse(0L))
            .description("Age in seconds of the oldest unpublished quiz completion event")
            .register(registry);
    }
}
