package com.backendatlas.learning;

import tools.jackson.databind.ObjectMapper;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.boot.autoconfigure.condition.ConditionalOnProperty;
import org.springframework.kafka.core.KafkaTemplate;
import org.springframework.stereotype.Component;
import org.springframework.transaction.support.TransactionSynchronization;
import org.springframework.transaction.support.TransactionSynchronizationManager;

@Component
@ConditionalOnProperty(prefix="app.kafka", name="enabled", havingValue="true")
public class KafkaQuizEventPublisher implements QuizEventPublisher {
    private static final Logger log = LoggerFactory.getLogger(KafkaQuizEventPublisher.class);
    private final KafkaTemplate<String, String> kafka;
    private final ObjectMapper mapper;

    public KafkaQuizEventPublisher(KafkaTemplate<String, String> kafka, ObjectMapper mapper) {
        this.kafka = kafka;
        this.mapper = mapper;
    }

    @Override
    public void publish(QuizCompletedEvent event) {
        // Publish only after the quiz transaction commits, so consumers never see an event
        // for a quiz attempt that later rolls back in MySQL.
        if (TransactionSynchronizationManager.isSynchronizationActive()) {
            TransactionSynchronizationManager.registerSynchronization(new TransactionSynchronization() {
                @Override
                public void afterCommit() {
                    send(event);
                }
            });
        } else {
            send(event);
        }
    }

    private void send(QuizCompletedEvent event) {
        try {
            String json = mapper.writeValueAsString(event);
            kafka.send("atlas.quiz.completed", String.valueOf(event.attemptId()), json)
                    .whenComplete((result, failure) -> {
                        if (failure != null) {
                            log.error("Kafka publish failed for quiz attempt {}", event.attemptId(), failure);
                        } else {
                            log.debug("Published quiz completion event for attempt {}", event.attemptId());
                        }
                    });
        } catch (Exception ex) {
            log.error("Unable to publish quiz completion event for attempt {}", event.attemptId(), ex);
        }
    }
}
