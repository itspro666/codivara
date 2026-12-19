package com.backendatlas.admin;

import com.backendatlas.catalog.LanguageRepository;
import com.backendatlas.catalog.TechnologyRepository;
import com.backendatlas.catalog.Topic;
import com.backendatlas.catalog.TopicRepository;
import com.backendatlas.common.ApiDtos.OptionInput;
import com.backendatlas.common.ApiDtos.QuestionCreate;
import com.backendatlas.question.Difficulty;
import com.backendatlas.question.QuestionRepository;
import org.junit.jupiter.api.Test;

import java.util.List;
import java.util.Optional;

import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.mockito.Mockito.*;

class AdminServiceQuestionValidationTest {
    private final LanguageRepository languages = mock(LanguageRepository.class);
    private final TechnologyRepository technologies = mock(TechnologyRepository.class);
    private final TopicRepository topics = mock(TopicRepository.class);
    private final QuestionRepository questions = mock(QuestionRepository.class);
    private final AdminService service = new AdminService(languages, technologies, topics, questions);

    @Test
    void textQuestionCannotPersistMultipleChoiceOptions() {
        when(topics.findById(7L)).thenReturn(Optional.of(mock(Topic.class)));
        QuestionCreate request = new QuestionCreate(
                7L, "What is Java?", Difficulty.BEGINNER, "FRESHER", "TEXT",
                "Java is a programming language.", "Detailed explanation.",
                null, null, null, null, null, null, null, false,
                List.of(new OptionInput("Option A", true, 0)));

        assertThrows(IllegalArgumentException.class, () -> service.addQuestion(request));

        verify(questions, never()).save(any());
    }
}
