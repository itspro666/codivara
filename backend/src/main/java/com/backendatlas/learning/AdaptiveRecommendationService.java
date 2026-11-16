package com.backendatlas.learning;

import com.backendatlas.auth.CurrentUserService;
import com.backendatlas.catalog.Topic;
import com.backendatlas.catalog.TopicRepository;
import com.backendatlas.learning.AdaptiveRecommendationDtos.RecommendationDto;
import com.backendatlas.question.QuestionRepository;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.time.LocalDateTime;
import java.util.*;

@Service
public class AdaptiveRecommendationService {
    private final CurrentUserService currentUser;
    private final TopicRepository topics;
    private final QuestionRepository questions;
    private final QuestionProgressRepository progress;
    private final QuizAttemptRepository attempts;

    public AdaptiveRecommendationService(CurrentUserService currentUser, TopicRepository topics,
                                          QuestionRepository questions, QuestionProgressRepository progress,
                                          QuizAttemptRepository attempts) {
        this.currentUser = currentUser;
        this.topics = topics;
        this.questions = questions;
        this.progress = progress;
        this.attempts = attempts;
    }

    @Transactional(readOnly = true)
    public List<RecommendationDto> recommendations(int requestedLimit) {
        Long userId = currentUser.requireUser().getId();
        int limit = Math.max(1, Math.min(requestedLimit, 12));
        Map<Long, Integer> questionCounts = new HashMap<>();
        for (Object[] row : questions.countPublishedQuestionsByTopic()) {
            questionCounts.put(((Number) row[0]).longValue(), safeInt((Number) row[1]));
        }

        Map<Long, TopicProgress> progressByTopic = new HashMap<>();
        LocalDateTime now = LocalDateTime.now();
        for (TopicProgressStats stats : progress.summarizeTopicProgress(userId, now)) {
            TopicProgress state = progressByTopic.computeIfAbsent(stats.getTopicId(), ignored -> new TopicProgress());
            int count = safeInt(stats.getProgressCount());
            switch (stats.getProgressStatus()) {
                case GOT_IT -> state.mastered += count;
                case LEARNING -> state.learning += count;
                case REVIEW -> state.review += count;
            }
            state.due += safeInt(stats.getDueCount());
        }

        Map<Long, QuizPerformance> quizByTopic = new HashMap<>();
        for (TopicQuizPerformance stats : attempts.summarizeTopicPerformance(userId)) {
            quizByTopic.put(stats.getTopicId(), new QuizPerformance(
                    safeInt(stats.getTotalQuestions()), safeInt(stats.getCorrectAnswers())));
        }

        List<RankedRecommendation> ranked = new ArrayList<>();
        for (Topic topic : topics.findAllByActiveTrueOrderByTitleAsc()) {
            if (!topic.getTechnology().isActive()) continue;
            Long topicId = topic.getId();
            int available = questionCounts.getOrDefault(topicId, 0);
            if (available == 0) continue;
            TopicProgress p = progressByTopic.getOrDefault(topicId, new TopicProgress());
            QuizPerformance q = quizByTopic.getOrDefault(topicId, new QuizPerformance(0, 0));
            double accuracy = q.attemptedQuestions == 0 ? 0.0 : q.correctAnswers * 100.0 / q.attemptedQuestions;
            RecommendationPolicy.Decision decision = RecommendationPolicy.decide(
                    available, Math.min(p.mastered, available), p.learning, p.review, p.due,
                    q.attemptedQuestions, accuracy);
            if (decision == null) continue;
            Double displayedAccuracy = q.attemptedQuestions == 0 ? null : Math.round(accuracy * 10.0) / 10.0;
            ranked.add(new RankedRecommendation(decision.priority(), topic.getTitle(),
                    new RecommendationDto(topicId, topic.getTitle(), topic.getTechnology().getName(), available,
                            Math.min(p.mastered, available), p.due, q.attemptedQuestions, displayedAccuracy,
                            decision.focus(), decision.headline(), decision.reason(), decision.actionLabel())));
        }
        return ranked.stream()
                .sorted(Comparator.comparingInt(RankedRecommendation::priority).reversed()
                        .thenComparing(r -> r.topicTitle().toLowerCase(Locale.ROOT))
                        .thenComparing(r -> r.dto().technologyName().toLowerCase(Locale.ROOT))
                        .thenComparing(r -> r.dto().topicId()))
                .limit(limit).map(RankedRecommendation::dto).toList();
    }

    private static int safeInt(Number value) {
        if (value == null) return 0;
        return (int) Math.min(Integer.MAX_VALUE, Math.max(0L, value.longValue()));
    }

    private static final class TopicProgress {
        int mastered;
        int learning;
        int review;
        int due;
    }

    private record QuizPerformance(int attemptedQuestions, int correctAnswers) {}
    private record RankedRecommendation(int priority, String topicTitle, RecommendationDto dto) {}
}
