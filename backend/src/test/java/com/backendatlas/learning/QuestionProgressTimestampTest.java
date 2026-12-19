package com.backendatlas.learning;

import org.junit.jupiter.api.Test;

import java.time.LocalDateTime;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;

class QuestionProgressTimestampTest {
    @Test
    void recordsTheExactTimestampUsedToCalculateTheNextReview() {
        LocalDateTime reviewedAt = LocalDateTime.of(2026, 12, 8, 10, 15, 30);
        LocalDateTime nextReviewAt = reviewedAt.plusDays(3);
        QuestionProgress progress = new QuestionProgress(null, null, ProgressStatus.LEARNING);

        progress.update(ProgressStatus.GOT_IT, nextReviewAt, reviewedAt);

        assertEquals(1, progress.getReviewCount());
        assertEquals(ProgressStatus.GOT_IT, progress.getStatus());
        assertEquals(reviewedAt, progress.getLastReviewedAt());
        assertEquals(nextReviewAt, progress.getNextReviewAt());
    }

    @Test
    void rejectsMissingReviewTimestampsAndStatus() {
        QuestionProgress progress = new QuestionProgress(null, null, ProgressStatus.LEARNING);
        LocalDateTime now = LocalDateTime.of(2026, 12, 8, 10, 15);

        assertThrows(NullPointerException.class, () -> progress.update(null, now, now));
        assertThrows(NullPointerException.class, () -> progress.update(ProgressStatus.REVIEW, null, now));
        assertThrows(NullPointerException.class, () -> progress.update(ProgressStatus.REVIEW, now, null));
        assertEquals(0, progress.getReviewCount());
    }
}
