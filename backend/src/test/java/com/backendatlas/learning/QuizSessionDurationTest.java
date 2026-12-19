package com.backendatlas.learning;

import org.junit.jupiter.api.Test;

import java.time.LocalDateTime;
import java.util.List;

import static org.junit.jupiter.api.Assertions.assertEquals;

class QuizSessionDurationTest {
    @Test
    void measuresElapsedTimeUsingServerTimestamps() {
        LocalDateTime startedAt = LocalDateTime.of(2026, 11, 28, 10, 0, 0);
        QuizSession session = sessionStartedAt(startedAt);

        assertEquals(125, session.elapsedDurationSeconds(startedAt.plusSeconds(125)));
    }

    @Test
    void clampsNegativeElapsedTimeToZero() {
        LocalDateTime startedAt = LocalDateTime.of(2026, 11, 28, 10, 0, 0);
        QuizSession session = sessionStartedAt(startedAt);

        assertEquals(0, session.elapsedDurationSeconds(startedAt.minusSeconds(5)));
    }

    @Test
    void capsElapsedTimeAtTheMaximumAcceptedSessionDuration() {
        LocalDateTime startedAt = LocalDateTime.of(2026, 11, 28, 10, 0, 0);
        QuizSession session = sessionStartedAt(startedAt);

        assertEquals(7200, session.elapsedDurationSeconds(startedAt.plusHours(5)));
    }

    private QuizSession sessionStartedAt(LocalDateTime startedAt) {
        return new QuizSession("00000000-0000-0000-0000-000000000001",
                null, null, List.of(1L, 2L, 3L), startedAt.plusHours(1), startedAt);
    }
}
