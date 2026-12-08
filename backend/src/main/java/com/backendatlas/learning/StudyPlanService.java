package com.backendatlas.learning;

import com.backendatlas.auth.AppUser;
import com.backendatlas.auth.CurrentUserService;
import com.backendatlas.learning.StudyPlanDtos.*;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.sql.Date;
import java.time.LocalDate;
import java.util.*;

@Service
public class StudyPlanService {
    private static final int DEFAULT_QUESTION_TARGET = 10;
    private static final int DEFAULT_MINUTE_TARGET = 20;
    private final JdbcTemplate jdbc;
    private final CurrentUserService currentUser;

    public StudyPlanService(JdbcTemplate jdbc, CurrentUserService currentUser) {
        this.jdbc = jdbc;
        this.currentUser = currentUser;
    }

    @Transactional
    public void recordQuiz(Long userId, int questions, int durationSeconds) {
        if (userId == null || userId <= 0) {
            throw new IllegalArgumentException("A valid account is required to record quiz activity.");
        }
        int safeQuestions = Math.max(0, Math.min(questions, 100));
        int safeSeconds = Math.max(0, Math.min(durationSeconds, 21600));
        jdbc.update("""
                INSERT INTO learning_daily_activity
                    (user_id, activity_date, questions_completed, seconds_practiced, quiz_attempts, updated_at)
                VALUES (?, ?, ?, ?, 1, CURRENT_TIMESTAMP(6))
                ON DUPLICATE KEY UPDATE
                    questions_completed = LEAST(questions_completed + VALUES(questions_completed), 100000),
                    seconds_practiced = LEAST(seconds_practiced + VALUES(seconds_practiced), 86400),
                    quiz_attempts = LEAST(quiz_attempts + 1, 100000),
                    updated_at = CURRENT_TIMESTAMP(6)
                """, userId, Date.valueOf(LocalDate.now()), safeQuestions, safeSeconds);
    }

    @Transactional
    public StudyPlanSummary getSummary() {
        AppUser user = currentUser.requireUser();
        Long userId = user.getId();
        ensureGoal(userId);
        GoalDto goal = jdbc.queryForObject(
                "SELECT daily_question_target, daily_minute_target FROM learning_study_goals WHERE user_id = ?",
                (rs, row) -> new GoalDto(rs.getInt(1), rs.getInt(2)), userId);

        LocalDate today = LocalDate.now();
        Map<LocalDate, ActivityDayDto> activity = new HashMap<>();
        jdbc.query("""
                SELECT activity_date, questions_completed, seconds_practiced, quiz_attempts
                FROM learning_daily_activity
                WHERE user_id = ? AND activity_date BETWEEN ? AND ?
                ORDER BY activity_date ASC
                """, rs -> {
            LocalDate date = rs.getDate("activity_date").toLocalDate();
            int questions = rs.getInt("questions_completed");
            int minutes = rs.getInt("seconds_practiced") / 60;
            int attempts = rs.getInt("quiz_attempts");
            activity.put(date, new ActivityDayDto(date, questions, minutes, attempts,
                    questions >= goal.dailyQuestionTarget() && minutes >= goal.dailyMinuteTarget()));
        }, userId, Date.valueOf(today.minusDays(29)), Date.valueOf(today));

        ActivityDayDto todayActivity = activity.getOrDefault(today, new ActivityDayDto(today, 0, 0, 0, false));
        List<LocalDate> recentActiveDates = activity.values().stream()
                .filter(day -> day.quizAttempts() > 0)
                .map(ActivityDayDto::date).sorted().toList();
        Streaks streaks = loadStreaks(userId, today);
        int activeWeek = (int) recentActiveDates.stream().filter(d -> !d.isBefore(today.minusDays(6))).count();
        int active30 = recentActiveDates.size();
        List<ActivityDayDto> recent = new ArrayList<>();
        for (int offset = 29; offset >= 0; offset--) {
            LocalDate date = today.minusDays(offset);
            recent.add(activity.getOrDefault(date, new ActivityDayDto(date, 0, 0, 0, false)));
        }
        boolean questionMet = todayActivity.questionsCompleted() >= goal.dailyQuestionTarget();
        boolean minuteMet = todayActivity.minutesPracticed() >= goal.dailyMinuteTarget();
        return new StudyPlanSummary(goal, today, todayActivity.questionsCompleted(), todayActivity.minutesPracticed(),
                todayActivity.quizAttempts(), questionMet, minuteMet, questionMet && minuteMet,
                streaks.current(), streaks.longest(), activeWeek, active30, List.copyOf(recent));
    }

    @Transactional
    public GoalDto updateGoal(GoalUpdateRequest request) {
        Long userId = currentUser.requireUser().getId();
        jdbc.update("""
                INSERT INTO learning_study_goals (user_id, daily_question_target, daily_minute_target, updated_at)
                VALUES (?, ?, ?, CURRENT_TIMESTAMP(6))
                ON DUPLICATE KEY UPDATE daily_question_target = VALUES(daily_question_target),
                    daily_minute_target = VALUES(daily_minute_target), updated_at = CURRENT_TIMESTAMP(6)
                """, userId, request.dailyQuestionTarget(), request.dailyMinuteTarget());
        return new GoalDto(request.dailyQuestionTarget(), request.dailyMinuteTarget());
    }

    private void ensureGoal(Long userId) {
        jdbc.update("""
                INSERT IGNORE INTO learning_study_goals
                    (user_id, daily_question_target, daily_minute_target, updated_at)
                VALUES (?, ?, ?, CURRENT_TIMESTAMP(6))
                """, userId, DEFAULT_QUESTION_TARGET, DEFAULT_MINUTE_TARGET);
    }

    private Streaks loadStreaks(Long userId, LocalDate today) {
        return jdbc.queryForObject("""
                WITH active_days AS (
                    SELECT activity_date,
                           ROW_NUMBER() OVER (ORDER BY activity_date) AS sequence_number
                    FROM learning_daily_activity
                    WHERE user_id = ? AND activity_date <= ? AND quiz_attempts > 0
                ),
                streak_groups AS (
                    SELECT activity_date,
                           DATE_SUB(activity_date, INTERVAL sequence_number DAY) AS streak_group
                    FROM active_days
                ),
                streak_runs AS (
                    SELECT MAX(activity_date) AS end_date, COUNT(*) AS run_length
                    FROM streak_groups
                    GROUP BY streak_group
                )
                SELECT COALESCE(MAX(run_length), 0) AS longest_streak,
                       COALESCE(MAX(CASE
                           WHEN end_date = ? OR end_date = ? THEN run_length
                           ELSE 0
                       END), 0) AS current_streak
                FROM streak_runs
                """,
                (rs, row) -> new Streaks(rs.getInt("current_streak"), rs.getInt("longest_streak")),
                userId, Date.valueOf(today), Date.valueOf(today), Date.valueOf(today.minusDays(1)));
    }

    static Streaks calculateStreaks(List<LocalDate> activeDates, LocalDate today) {
        if (activeDates == null || activeDates.isEmpty()) return new Streaks(0, 0);
        Set<LocalDate> dates = new HashSet<>(activeDates);
        LocalDate cursor = dates.contains(today) ? today : today.minusDays(1);
        int current = 0;
        while (dates.contains(cursor)) {
            current++;
            cursor = cursor.minusDays(1);
        }
        int longest = 0;
        int run = 0;
        LocalDate previous = null;
        for (LocalDate date : new TreeSet<>(dates)) {
            if (previous != null && date.equals(previous.plusDays(1))) run++;
            else run = 1;
            longest = Math.max(longest, run);
            previous = date;
        }
        return new Streaks(current, longest);
    }

    record Streaks(int current, int longest) {}
}
