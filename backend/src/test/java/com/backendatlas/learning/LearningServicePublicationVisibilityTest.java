package com.backendatlas.learning;

import com.backendatlas.auth.AppUser;
import com.backendatlas.auth.CurrentUserService;
import com.backendatlas.catalog.TopicRepository;
import com.backendatlas.question.QuestionRepository;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

import java.time.LocalDateTime;
import java.util.List;
import java.util.Optional;

import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.mockito.ArgumentMatchers.*;
import static org.mockito.Mockito.*;

class LearningServicePublicationVisibilityTest {
    private final CurrentUserService currentUser = mock(CurrentUserService.class);
    private final AppUser user = mock(AppUser.class);
    private final QuestionRepository questions = mock(QuestionRepository.class);
    private final TopicRepository topics = mock(TopicRepository.class);
    private final QuestionProgressRepository progress = mock(QuestionProgressRepository.class);
    private final BookmarkRepository bookmarks = mock(BookmarkRepository.class);
    private final QuizAttemptRepository attempts = mock(QuizAttemptRepository.class);
    private final QuizAttemptAnswerRepository answers = mock(QuizAttemptAnswerRepository.class);
    private final QuestionOptionRepository options = mock(QuestionOptionRepository.class);
    private final QuizEventPublisher eventPublisher = mock(QuizEventPublisher.class);
    private final QuizSessionRepository quizSessions = mock(QuizSessionRepository.class);
    private final StudyPlanService studyPlan = mock(StudyPlanService.class);
    private final LearningService service = new LearningService(currentUser, questions, topics, progress,
            bookmarks, attempts, answers, options, eventPublisher, quizSessions, studyPlan);

    @BeforeEach
    void setUp() {
        when(user.getId()).thenReturn(21L);
        when(currentUser.requireUser()).thenReturn(user);
    }

    @Test
    void dueReviewListOnlyQueriesPublishedQuestions() {
        when(progress.findAllByUser_IdAndQuestion_PublishedTrueAndNextReviewAtLessThanEqualOrderByNextReviewAtAsc(
                eq(21L), any(LocalDateTime.class))).thenReturn(List.of());

        service.dueForReview();

        verify(progress).findAllByUser_IdAndQuestion_PublishedTrueAndNextReviewAtLessThanEqualOrderByNextReviewAtAsc(
                eq(21L), any(LocalDateTime.class));
        verify(progress, never()).findAllByUser_IdAndNextReviewAtLessThanEqualOrderByNextReviewAtAsc(
                anyLong(), any(LocalDateTime.class));
    }

    @Test
    void bookmarkListOnlyQueriesPublishedQuestions() {
        when(bookmarks.findAllByUser_IdAndQuestion_PublishedTrueOrderByCreatedAtDesc(21L)).thenReturn(List.of());

        service.bookmarkedQuestions();

        verify(bookmarks).findAllByUser_IdAndQuestion_PublishedTrueOrderByCreatedAtDesc(21L);
        verify(bookmarks, never()).findAllByUser_IdOrderByCreatedAtDesc(21L);
    }

    @Test
    void progressStatusDoesNotExposeStateForAnUnpublishedQuestion() {
        when(questions.findByIdAndPublishedTrue(99L)).thenReturn(Optional.empty());

        assertThrows(IllegalArgumentException.class, () -> service.progressStatus(99L));

        verify(progress, never()).findByUser_IdAndQuestion_Id(21L, 99L);
    }

    @Test
    void dashboardAndProgressSummaryUsePublishedQuestionCounts() {
        when(progress.findAllByUser_IdAndQuestion_PublishedTrueAndNextReviewAtLessThanEqualOrderByNextReviewAtAsc(
                eq(21L), any(LocalDateTime.class))).thenReturn(List.of());
        when(bookmarks.findAllByUser_IdAndQuestion_PublishedTrueOrderByCreatedAtDesc(21L)).thenReturn(List.of());

        service.dashboard();
        service.progressSummary();

        verify(progress, times(2))
                .findAllByUser_IdAndQuestion_PublishedTrueAndNextReviewAtLessThanEqualOrderByNextReviewAtAsc(
                        eq(21L), any(LocalDateTime.class));
        verify(progress).countByUser_IdAndQuestion_PublishedTrueAndStatus(21L, ProgressStatus.GOT_IT);
        verify(progress).countByUser_IdAndQuestion_PublishedTrueAndStatus(21L, ProgressStatus.LEARNING);
        verify(progress).countByUser_IdAndQuestion_PublishedTrueAndStatus(21L, ProgressStatus.REVIEW);
        verify(bookmarks).findAllByUser_IdAndQuestion_PublishedTrueOrderByCreatedAtDesc(21L);
    }
}
