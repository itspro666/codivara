package com.backendatlas.learning;

import com.backendatlas.auth.AppUser;
import jakarta.persistence.EntityNotFoundException;
import com.backendatlas.auth.CurrentUserService;
import com.backendatlas.question.Question;
import com.backendatlas.question.QuestionOptionRepository;
import com.backendatlas.catalog.TopicRepository;
import com.backendatlas.question.QuestionRepository;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.data.domain.PageImpl;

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
        when(currentUser.requireUserForUpdate()).thenReturn(user);
    }

    @Test
    void quizStartUsesBoundedCandidateQueryInsteadOfLoadingEntireQuestionBank() {
        when(questions.findPublicMcqCandidates(any())).thenReturn(new PageImpl<>(List.of()));

        assertThrows(IllegalArgumentException.class,
                () -> service.startQuiz(new com.backendatlas.common.ApiDtos.QuizStartRequest(null, 30)));

        verify(questions).findPublicMcqCandidates(argThat(pageable ->
                pageable.getPageNumber() == 0 && pageable.getPageSize() == 500));
        verify(questions, never()).findAllPublic();
    }

    @Test
    void progressUpdateLocksAccountAndReadsExistingProgressOnlyOnce() {
        Question question = mock(Question.class);
        when(questions.findPublicById(99L)).thenReturn(Optional.of(question));
        when(progress.findByUser_IdAndQuestion_Id(21L, 99L)).thenReturn(Optional.empty());

        service.updateProgress(99L, ProgressStatus.LEARNING);

        verify(currentUser).requireUserForUpdate();
        verify(progress, times(1)).findByUser_IdAndQuestion_Id(21L, 99L);
        verify(progress).save(any(QuestionProgress.class));
    }

    @Test
    void dueReviewListOnlyQueriesPublishedQuestions() {
        when(progress.findDuePublicProgress(
                eq(21L), any(LocalDateTime.class))).thenReturn(List.of());

        service.dueForReview();

        verify(progress).findDuePublicProgress(
                eq(21L), any(LocalDateTime.class));
    }

    @Test
    void dueReviewListLoadsBookmarkStateInOneAccountScopedBatch() {
        Question question = mock(Question.class, RETURNS_DEEP_STUBS);
        when(question.getId()).thenReturn(99L);
        when(question.getOptions()).thenReturn(List.of());
        when(question.getTopic().getTechnology().getLanguage().getName()).thenReturn("Java");
        QuestionProgress item = mock(QuestionProgress.class);
        when(item.getQuestion()).thenReturn(question);
        when(item.getStatus()).thenReturn(ProgressStatus.REVIEW);
        when(progress.findDuePublicProgress(eq(21L), any(LocalDateTime.class))).thenReturn(List.of(item));
        when(bookmarks.findQuestionIdsByUserIdAndQuestionIds(21L, List.of(99L))).thenReturn(List.of(99L));

        var result = service.dueForReview();

        org.junit.jupiter.api.Assertions.assertEquals(1, result.size());
        org.junit.jupiter.api.Assertions.assertTrue(result.getFirst().bookmarked());
        verify(bookmarks).findQuestionIdsByUserIdAndQuestionIds(21L, List.of(99L));
        verify(bookmarks, never()).existsByUser_IdAndQuestion_Id(anyLong(), anyLong());
    }

    @Test
    void bookmarkListOnlyQueriesPublishedQuestions() {
        when(bookmarks.findAllPublicByUserId(21L)).thenReturn(List.of());

        service.bookmarkedQuestions();

        verify(bookmarks).findAllPublicByUserId(21L);
    }

    @Test
    void paginatedBookmarkReadCapsRequestedPageSize() {
        when(bookmarks.findPublicPageByUserId(eq(21L), any()))
                .thenReturn(new PageImpl<>(List.of()));

        service.bookmarkedQuestions(0, 1000);

        verify(bookmarks).findPublicPageByUserId(eq(21L), argThat(pageable ->
                pageable.getPageNumber() == 0 && pageable.getPageSize() == 100));
    }

    @Test
    void paginatedDueReviewCapsPageSizeAndUsesAccountScopedQuery() {
        when(progress.findDuePublicProgressPage(eq(21L), any(LocalDateTime.class), isNull(), any()))
                .thenReturn(new PageImpl<>(List.of()));

        service.dueForReview(null, 0, 1000);

        verify(progress).findDuePublicProgressPage(eq(21L), any(LocalDateTime.class), isNull(),
                argThat(pageable -> pageable.getPageNumber() == 0 && pageable.getPageSize() == 100));
        verify(bookmarks, never()).findQuestionIdsByUserIdAndQuestionIds(anyLong(), anyList());
    }

    @Test
    void progressStatusDoesNotExposeStateForAnUnpublishedQuestion() {
        when(questions.findPublicById(99L)).thenReturn(Optional.empty());

        assertThrows(EntityNotFoundException.class, () -> service.progressStatus(99L));

        verify(progress, never()).findByUser_IdAndQuestion_Id(21L, 99L);
    }

    @Test
    void dashboardAndProgressSummaryUsePublishedQuestionCounts() {
        when(progress.countDuePublicProgress(
                eq(21L), any(LocalDateTime.class))).thenReturn(0L);
        when(bookmarks.countPublicByUserId(21L)).thenReturn(0L);

        service.dashboard();
        service.progressSummary();

        verify(progress, times(2))
                .countDuePublicProgress(
                        eq(21L), any(LocalDateTime.class));
        verify(progress, times(2)).countPublicProgressByStatus(21L, ProgressStatus.GOT_IT);
        verify(progress).countPublicProgressByStatus(21L, ProgressStatus.LEARNING);
        verify(progress).countPublicProgressByStatus(21L, ProgressStatus.REVIEW);
        verify(bookmarks).countPublicByUserId(21L);
    }
}
