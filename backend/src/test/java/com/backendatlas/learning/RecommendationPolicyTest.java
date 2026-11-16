package com.backendatlas.learning;

import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

class RecommendationPolicyTest {
    @Test
    void overdueRevisionIsAlwaysTheHighestFocus() {
        var decision = RecommendationPolicy.decide(20, 10, 2, 4, 3, 20, 90.0);
        assertEquals("REVIEW_DUE", decision.focus());
        assertTrue(decision.reason().contains("3 questions are due"));
        var weakArea = RecommendationPolicy.decide(12, 2, 0, 0, 0, 8, 0.0);
        assertTrue(decision.priority() > weakArea.priority());
    }

    @Test
    void persistentlyLowAccuracyIsFlaggedAfterEnoughQuestions() {
        var decision = RecommendationPolicy.decide(12, 2, 0, 0, 0, 8, 42.5);
        assertEquals("NEEDS_PRACTICE", decision.focus());
        assertTrue(decision.reason().contains("43%"));
    }

    @Test
    void inProgressWorkRanksAheadOfAnUnexploredTopic() {
        var active = RecommendationPolicy.decide(10, 2, 3, 1, 0, 0, 0.0);
        var fresh = RecommendationPolicy.decide(10, 0, 0, 0, 0, 0, 0.0);
        assertEquals("CONTINUE_LEARNING", active.focus());
        assertEquals("START_TOPIC", fresh.focus());
        assertTrue(active.priority() > fresh.priority());
    }

    @Test
    void oneLowScoreRequestsMorePracticeWithoutCallingItAWeakArea() {
        var decision = RecommendationPolicy.decide(10, 0, 0, 0, 0, 2, 60.0);
        assertEquals("BUILD_CONFIDENCE", decision.focus());
        assertFalse(decision.focus().equals("NEEDS_PRACTICE"));
    }

    @Test
    void partiallyMasteredTopicIsRecommendedAsContinuedLearning() {
        var decision = RecommendationPolicy.decide(10, 3, 0, 0, 0, 0, 0.0);
        assertEquals("CONTINUE_LEARNING", decision.focus());
        assertTrue(decision.reason().contains("3 of 10 questions"));
    }

    @Test
    void masteredTopicWithoutDueWorkIsNotRecommended() {
        assertNull(RecommendationPolicy.decide(10, 10, 0, 0, 0, 10, 95.0));
    }

    @Test
    void aLowScoreCanStillSurfaceEvenWhenLearnerMarkedAllQuestionsMastered() {
        var decision = RecommendationPolicy.decide(10, 10, 0, 0, 0, 10, 55.0);
        assertNotNull(decision);
        assertEquals("NEEDS_PRACTICE", decision.focus());
    }
}
