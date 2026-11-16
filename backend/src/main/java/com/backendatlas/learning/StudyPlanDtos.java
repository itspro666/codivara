package com.backendatlas.learning;

import jakarta.validation.constraints.Max;
import jakarta.validation.constraints.Min;
import java.time.LocalDate;

public final class StudyPlanDtos {
    private StudyPlanDtos() {}

    public record GoalUpdateRequest(
            @Min(1) @Max(100) int dailyQuestionTarget,
            @Min(5) @Max(360) int dailyMinuteTarget) {}

    public record GoalDto(int dailyQuestionTarget, int dailyMinuteTarget) {}

    public record ActivityDayDto(LocalDate date, int questionsCompleted, int minutesPracticed,
                                 int quizAttempts, boolean goalMet) {}

    public record StudyPlanSummary(
            GoalDto goal,
            LocalDate today,
            int todayQuestions,
            int todayMinutes,
            int todayQuizAttempts,
            boolean questionGoalMet,
            boolean minuteGoalMet,
            boolean dailyGoalMet,
            int currentStreak,
            int longestStreak,
            int activeDaysThisWeek,
            int activeDaysLast30,
            java.util.List<ActivityDayDto> recentActivity) {}
}
