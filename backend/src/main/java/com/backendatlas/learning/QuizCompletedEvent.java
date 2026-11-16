package com.backendatlas.learning;

import java.time.Instant;

public record QuizCompletedEvent(Long attemptId, Long userId, Long topicId, int totalQuestions,
                                 int correctAnswers, double scorePercent, Instant occurredAt) {}
