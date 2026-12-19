package com.backendatlas.common;

import com.backendatlas.learning.ProgressStatus;
import com.backendatlas.question.Difficulty;
import jakarta.validation.Valid;
import jakarta.validation.constraints.*;
import java.time.LocalDateTime;
import java.util.List;
import java.util.Map;

public final class ApiDtos {
    private ApiDtos() {}

    public record RegisterRequest(@NotBlank @Size(max=80) String displayName,
                                  @NotBlank @Email @Size(max=190) String email,
                                  @NotBlank @Size(min=8,max=72) String password) {}
    public record LoginRequest(@NotBlank @Email @Size(max=190) String email, @NotBlank String password) {}
    public record AuthResponse(String accessToken, String tokenType, long expiresInSeconds, UserDto user) {}
    public record UserDto(Long id, String displayName, String email, String role) {}

    public record LanguageCreate(@NotBlank @Size(max=100) String name, @NotBlank @Size(max=110) String slug, @Size(max=2000) String description) {}
    public record TechnologyCreate(@NotNull Long languageId, @NotBlank @Size(max=120) String name,
                                   @NotBlank @Size(max=140) String slug, @Size(max=2000) String description) {}
    public record TopicCreate(@NotNull Long technologyId, @NotBlank @Size(max=160) String title,
                              @NotBlank @Size(max=180) String slug, @Size(max=3000) String description, int sortOrder) {}
    public record OptionInput(@NotBlank @Size(max=700) String optionText, boolean correct, int sortOrder) {}
    public record QuestionCreate(@NotNull @Positive Long topicId, @NotBlank @Size(max=500) String title,
                                 @NotNull Difficulty difficulty, @NotBlank @Size(max=30) String experienceLevel,
                                 @NotBlank @Size(max=30) String questionType, @NotBlank @Size(max=10000) String shortAnswer,
                                 @NotBlank @Size(max=100000) String detailedAnswer,
                                 @Size(max=100000) String codeExample, @Size(max=80) String codeLanguage,
                                 @Size(max=10000) String realWorldExample, @Size(max=10000) String commonMistakes,
                                 @Size(max=10000) String followUpQuestions, @Size(max=10000) String officialResources,
                                 @Size(max=3000) String tags, boolean published,
                                 @Size(max=10) List<@NotNull @Valid OptionInput> options) {}

    public record LanguageDto(Long id, String name, String slug, String description) implements java.io.Serializable {}
    public record TechnologyDto(Long id, Long languageId, String languageName, String name, String slug, String description) implements java.io.Serializable {}
    public record TopicDto(Long id, Long technologyId, String technologyName, String title, String slug, String description, int sortOrder) implements java.io.Serializable {}
    public record OptionDto(Long id, String optionText, int sortOrder) {}
    public record QuestionDto(Long id, String title, Difficulty difficulty, String experienceLevel,
                              String questionType, String shortAnswer, String detailedAnswer,
                              String codeExample, String codeLanguage, String realWorldExample,
                              String commonMistakes, String followUpQuestions, String officialResources,
                              String tags, Long topicId, String topicTitle, Long technologyId,
                              String technologyName, String languageName, List<OptionDto> options,
                              boolean bookmarked, ProgressStatus progressStatus) {}

    public record ProgressUpdate(@NotNull ProgressStatus status) {}
    public record DashboardSummary(long totalQuestions, long completedQuestions, long needsReview,
                                   long bookmarkedQuestions, double averageQuizScore, long quizAttempts) {}
    public record ProgressSummary(long learning, long review, long gotIt, long dueToday) {}
    // A null topicId requests a mixed-topic round across all published MCQs.
    public record QuizStartRequest(@Positive Long topicId, @Min(3) @Max(30) int limit) {}
    public record QuizQuestionDto(Long id, String title, Difficulty difficulty, List<OptionDto> options) {}
    public record QuizStartResponse(String sessionId, Long topicId, String topicTitle, List<QuizQuestionDto> questions) {}
    // A round may contain fewer questions than requested when the published pool is small.
    // A null selected option represents an intentionally unanswered question.
    public record QuizSubmitRequest(@NotBlank @Pattern(regexp="[0-9a-fA-F-]{36}") String sessionId, @NotNull @Size(min=1, max=30) Map<@NotNull @Positive Long, Long> answers,
                                    @Min(0) @Max(7200) int durationSeconds,
                                    @Pattern(regexp="QUIZ|MOCK_INTERVIEW|PRACTICE") String mode) {}
    public record QuizSubmitResponse(Long attemptId, int totalQuestions, int correctAnswers,
                                     double scorePercent, int durationSeconds, List<QuizResultItem> results) {}
    public record QuizResultItem(Long questionId, String questionTitle, Long selectedOptionId,
                                 String selectedOptionText, Long correctOptionId, String correctOptionText,
                                 boolean correct) {}
    public record AttemptDto(Long id, String mode, int totalQuestions, int correctAnswers,
                             double scorePercent, int durationSeconds, LocalDateTime createdAt) {}
}
