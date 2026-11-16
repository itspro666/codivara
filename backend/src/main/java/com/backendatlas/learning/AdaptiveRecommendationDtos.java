package com.backendatlas.learning;

public final class AdaptiveRecommendationDtos {
    private AdaptiveRecommendationDtos() {}

    public record RecommendationDto(
            Long topicId,
            String topicTitle,
            String technologyName,
            int questionCount,
            int masteredQuestions,
            int dueReviewQuestions,
            int attemptedQuestions,
            Double accuracyPercent,
            String focus,
            String headline,
            String reason,
            String actionLabel) {}
}
