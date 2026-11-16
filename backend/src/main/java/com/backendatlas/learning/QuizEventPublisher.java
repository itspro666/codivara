package com.backendatlas.learning;

public interface QuizEventPublisher {
    void publish(QuizCompletedEvent event);
}
