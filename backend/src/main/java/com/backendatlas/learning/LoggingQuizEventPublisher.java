package com.backendatlas.learning;


public class LoggingQuizEventPublisher implements QuizEventPublisher {
    @Override public void publish(QuizCompletedEvent event){ /* Outbox persistence is independent of Kafka availability. */ }
}
