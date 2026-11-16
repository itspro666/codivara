package com.backendatlas.learning;

import org.junit.jupiter.api.Test;
import java.time.LocalDate;
import java.util.List;
import static org.junit.jupiter.api.Assertions.assertEquals;

class StudyPlanServiceStreakTest {
    @Test
    void countsCurrentStreakWhenTodayIsActive() {
        LocalDate today = LocalDate.of(2026, 11, 15);
        StudyPlanService.Streaks result = StudyPlanService.calculateStreaks(
                List.of(today.minusDays(3), today.minusDays(2), today.minusDays(1), today), today);
        assertEquals(4, result.current());
        assertEquals(4, result.longest());
    }

    @Test
    void keepsYesterdayStreakAliveWhenTodayHasNoActivityYet() {
        LocalDate today = LocalDate.of(2026, 11, 15);
        StudyPlanService.Streaks result = StudyPlanService.calculateStreaks(
                List.of(today.minusDays(2), today.minusDays(1)), today);
        assertEquals(2, result.current());
        assertEquals(2, result.longest());
    }

    @Test
    void resetsCurrentStreakAfterMissedDayButKeepsLongest() {
        LocalDate today = LocalDate.of(2026, 11, 15);
        StudyPlanService.Streaks result = StudyPlanService.calculateStreaks(
                List.of(today.minusDays(5), today.minusDays(4), today.minusDays(1)), today);
        assertEquals(1, result.current());
        assertEquals(2, result.longest());
    }

    @Test
    void emptyHistoryHasNoStreak() {
        StudyPlanService.Streaks result = StudyPlanService.calculateStreaks(List.of(), LocalDate.now());
        assertEquals(0, result.current());
        assertEquals(0, result.longest());
    }
}
