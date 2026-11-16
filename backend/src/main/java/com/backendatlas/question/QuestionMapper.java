package com.backendatlas.question;

import com.backendatlas.common.ApiDtos.OptionDto;
import com.backendatlas.common.ApiDtos.QuestionDto;
import com.backendatlas.learning.ProgressStatus;
import java.util.List;

public final class QuestionMapper {
    private QuestionMapper() {}
    public static QuestionDto toDto(Question q, boolean bookmarked, ProgressStatus status) {
        var topic = q.getTopic(); var tech = topic.getTechnology(); var language = tech.getLanguage();
        List<OptionDto> options = q.getOptions().stream()
                .map(o -> new OptionDto(o.getId(), o.getOptionText(), o.getSortOrder())).toList();
        return new QuestionDto(q.getId(), q.getTitle(), q.getDifficulty(), q.getExperienceLevel(), q.getQuestionType(),
                q.getShortAnswer(), q.getDetailedAnswer(), q.getCodeExample(), q.getCodeLanguage(), q.getRealWorldExample(),
                q.getCommonMistakes(), q.getFollowUpQuestions(), q.getOfficialResources(), q.getTags(),
                topic.getId(), topic.getTitle(), tech.getId(), tech.getName(), language.getName(), options, bookmarked, status);
    }
}
