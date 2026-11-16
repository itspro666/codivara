package com.backendatlas.learning;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.boot.autoconfigure.condition.ConditionalOnProperty;
import org.springframework.stereotype.Component;

@Component
@ConditionalOnProperty(prefix="app.kafka", name="enabled", havingValue="false", matchIfMissing=true)
public class LoggingQuizEventPublisher implements QuizEventPublisher {
    private static final Logger log=LoggerFactory.getLogger(LoggingQuizEventPublisher.class);
    @Override public void publish(QuizCompletedEvent event){log.info("Quiz completion event (Kafka disabled): attemptId={}, score={}",event.attemptId(),event.scorePercent());}
}
