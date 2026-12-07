package com.backendatlas.learning;

import com.backendatlas.auth.AppUser;
import com.backendatlas.auth.CurrentUserService;
import com.backendatlas.common.ApiDtos.QuizSubmitRequest;
import com.backendatlas.question.Question;
import com.backendatlas.question.QuestionOption;
import com.backendatlas.question.QuestionOptionRepository;
import com.backendatlas.question.QuestionRepository;
import com.backendatlas.catalog.TopicRepository;
import org.junit.jupiter.api.Test;

import java.time.LocalDateTime;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Optional;

import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.mockito.ArgumentMatchers.*;
import static org.mockito.Mockito.*;

class QuizSubmissionAnswerIntegrityTest {

    @Test
    void rejectsQuestionWithNoCorrectOptionAtSubmissionTime() {
        assertInvalidCorrectOptionCount(0);
    }

    @Test
    void rejectsQuestionWithMultipleCorrectOptionsAtSubmissionTime() {
        assertInvalidCorrectOptionCount(2);
    }

    private void assertInvalidCorrectOptionCount(int correctCount) {
        CurrentUserService currentUser = mock(CurrentUserService.class);
        AppUser user = mock(AppUser.class);
        QuestionRepository questions = mock(QuestionRepository.class);
        TopicRepository topics = mock(TopicRepository.class);
        QuestionProgressRepository progress = mock(QuestionProgressRepository.class);
        BookmarkRepository bookmarks = mock(BookmarkRepository.class);
        QuizAttemptRepository attempts = mock(QuizAttemptRepository.class);
        QuizAttemptAnswerRepository answers = mock(QuizAttemptAnswerRepository.class);
        QuestionOptionRepository options = mock(QuestionOptionRepository.class);
        QuizEventPublisher events = mock(QuizEventPublisher.class);
        QuizSessionRepository sessions = mock(QuizSessionRepository.class);
        StudyPlanService studyPlan = mock(StudyPlanService.class);
        LearningService service = new LearningService(currentUser, questions, topics, progress, bookmarks,
                attempts, answers, options, events, sessions, studyPlan);

        QuizSession session = mock(QuizSession.class);
        Question question = mock(Question.class);
        QuestionOption first = mock(QuestionOption.class);
        QuestionOption second = mock(QuestionOption.class);
        LocalDateTime now = LocalDateTime.now();

        when(currentUser.requireUser()).thenReturn(user);
        when(user.getId()).thenReturn(42L);
        when(sessions.findByPublicIdAndUser_Id("00000000-0000-0000-0000-000000000001", 42L))
                .thenReturn(Optional.of(session));
        when(session.getSubmittedAt()).thenReturn(null);
        when(session.getExpiresAt()).thenReturn(now.plusMinutes(30));
        when(session.getQuestionIds()).thenReturn(List.of(101L));
        when(questions.findPublicById(101L)).thenReturn(Optional.of(question));
        when(question.getQuestionType()).thenReturn("MCQ");
        when(question.getOptions()).thenReturn(List.of(first, second));
        when(first.isCorrect()).thenReturn(correctCount >= 1);
        when(second.isCorrect()).thenReturn(correctCount >= 2);

        Map<Long, Long> submittedAnswers = new HashMap<>();
        submittedAnswers.put(101L, null);
        QuizSubmitRequest request = new QuizSubmitRequest(
                "00000000-0000-0000-0000-000000000001", submittedAnswers, 0, "QUIZ");

        assertThrows(IllegalArgumentException.class, () -> service.submitQuiz(request));

        verify(attempts, never()).save(any(QuizAttempt.class));
        verify(answers, never()).saveAll(any());
        verify(session, never()).markSubmitted(any(LocalDateTime.class));
        verify(studyPlan, never()).recordQuiz(anyLong(), anyInt(), anyInt());
    }
}
