package com.backendatlas.admin;

import com.backendatlas.catalog.*;
import com.backendatlas.common.ApiDtos.*;
import com.backendatlas.question.*;
import org.springframework.cache.annotation.CacheEvict;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
public class AdminService {
    private final LanguageRepository languages; private final TechnologyRepository technologies;
    private final TopicRepository topics; private final QuestionRepository questions;
    public AdminService(LanguageRepository languages, TechnologyRepository technologies, TopicRepository topics, QuestionRepository questions){
        this.languages=languages;this.technologies=technologies;this.topics=topics;this.questions=questions;
    }
    @Transactional @CacheEvict(cacheNames={"catalogLanguages","catalogTechnologies","catalogTopics"}, allEntries=true)
    public LanguageDto addLanguage(LanguageCreate request){
        String safeSlug=slug(request.slug());
        String safeName=request.name().trim();
        if(safeSlug.isBlank())throw new IllegalArgumentException("A language slug must contain at least one letter or number.");
        if(languages.findBySlugIgnoreCase(safeSlug).isPresent() || languages.existsByNameIgnoreCase(safeName))
            throw new IllegalArgumentException("A language with this name or slug already exists.");
        Language l=languages.save(new Language(safeName,safeSlug,request.description()));
        return new LanguageDto(l.getId(),l.getName(),l.getSlug(),l.getDescription());
    }
    @Transactional @CacheEvict(cacheNames={"catalogTechnologies","catalogTopics"}, allEntries=true)
    public TechnologyDto addTechnology(TechnologyCreate request){
        Language l=languages.findById(request.languageId()).orElseThrow(()->new IllegalArgumentException("Language not found."));
        String safeSlug=slug(request.slug());
        if(safeSlug.isBlank())throw new IllegalArgumentException("A technology slug must contain at least one letter or number.");
        if(technologies.existsByLanguage_IdAndSlugIgnoreCase(l.getId(),safeSlug))
            throw new IllegalArgumentException("This technology slug already exists under the selected language.");
        Technology t=technologies.save(new Technology(l,request.name().trim(),safeSlug,request.description()));
        return new TechnologyDto(t.getId(),l.getId(),l.getName(),t.getName(),t.getSlug(),t.getDescription());
    }
    @Transactional @CacheEvict(cacheNames="catalogTopics", allEntries=true)
    public TopicDto addTopic(TopicCreate request){
        Technology tech=technologies.findById(request.technologyId()).orElseThrow(()->new IllegalArgumentException("Technology not found."));
        String safeSlug=slug(request.slug());
        if(safeSlug.isBlank())throw new IllegalArgumentException("A topic slug must contain at least one letter or number.");
        if(topics.existsByTechnology_IdAndSlugIgnoreCase(tech.getId(),safeSlug))
            throw new IllegalArgumentException("This topic slug already exists under the selected technology.");
        Topic t=topics.save(new Topic(tech,request.title().trim(),safeSlug,request.description(),request.sortOrder()));
        return new TopicDto(t.getId(),tech.getId(),tech.getName(),t.getTitle(),t.getSlug(),t.getDescription(),t.getSortOrder());
    }
    @Transactional @CacheEvict(cacheNames="questionSearch", allEntries=true)
    public QuestionDto addQuestion(QuestionCreate request){
        Topic topic=topics.findById(request.topicId()).orElseThrow(()->new IllegalArgumentException("Topic not found."));
        String type=request.questionType().trim().toUpperCase(java.util.Locale.ROOT);
        if(!"MCQ".equals(type) && !"TEXT".equals(type)) throw new IllegalArgumentException("Question type must be TEXT or MCQ.");
        if("MCQ".equals(type)){
            if(request.options()==null || request.options().size()<2)throw new IllegalArgumentException("A multiple-choice question needs at least two options.");
            if(request.options().stream().filter(OptionInput::correct).count()!=1)throw new IllegalArgumentException("A multiple-choice question must have exactly one correct option.");
        } else if(request.options()!=null && !request.options().isEmpty()) {
            throw new IllegalArgumentException("Text questions cannot include multiple-choice options.");
        }
        Question q=new Question(topic,request.title().trim(),request.difficulty(),request.experienceLevel().trim().toUpperCase(java.util.Locale.ROOT),type,
                request.shortAnswer(),request.detailedAnswer(),request.codeExample(),request.codeLanguage(),request.realWorldExample(),
                request.commonMistakes(),request.followUpQuestions(),request.officialResources(),request.tags(),request.published());
        if(request.options()!=null) for(OptionInput o:request.options()) q.addOption(new QuestionOption(o.optionText(),o.correct(),o.sortOrder()));
        q=questions.save(q);
        return QuestionMapper.toDto(q,false,null);
    }
    @Transactional @CacheEvict(cacheNames="questionSearch", allEntries=true)
    public void setPublished(Long id, boolean published){
        Question q=questions.findById(id).orElseThrow(()->new IllegalArgumentException("Question not found."));q.setPublished(published);
    }
    private String slug(String value){return value.trim().toLowerCase(java.util.Locale.ROOT).replaceAll("[^a-z0-9]+","-").replaceAll("^-|-$","");}
}
