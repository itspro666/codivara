package com.backendatlas.catalog;

import com.backendatlas.common.ApiDtos.*;
import org.springframework.cache.annotation.Cacheable;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import java.util.List;

@Service
public class CatalogService {
    private final LanguageRepository languages; private final TechnologyRepository technologies; private final TopicRepository topics;
    public CatalogService(LanguageRepository languages, TechnologyRepository technologies, TopicRepository topics){this.languages=languages;this.technologies=technologies;this.topics=topics;}
    @Transactional(readOnly=true) @Cacheable("catalogLanguages")
    public List<LanguageDto> languages(){return languages.findAllByActiveTrueOrderByNameAsc().stream().map(l->new LanguageDto(l.getId(),l.getName(),l.getSlug(),l.getDescription())).toList();}
    @Transactional(readOnly=true) @Cacheable(value="catalogTechnologies", key="#languageId == null ? 'all' : #languageId")
    public List<TechnologyDto> technologies(Long languageId){
        var list=languageId==null?technologies.findAllByActiveTrueOrderByNameAsc():technologies.findAllByActiveTrueAndLanguage_IdOrderByNameAsc(languageId);
        return list.stream().map(t->new TechnologyDto(t.getId(),t.getLanguage().getId(),t.getLanguage().getName(),t.getName(),t.getSlug(),t.getDescription())).toList();
    }
    @Transactional(readOnly=true) @Cacheable(value="catalogTopics", key="#technologyId == null ? 'all' : #technologyId")
    public List<TopicDto> topics(Long technologyId){
        var list=technologyId==null?topics.findAllByActiveTrueOrderByTitleAsc():topics.findAllByActiveTrueAndTechnology_IdOrderBySortOrderAsc(technologyId);
        return list.stream().map(t->new TopicDto(t.getId(),t.getTechnology().getId(),t.getTechnology().getName(),t.getTitle(),t.getSlug(),t.getDescription(),t.getSortOrder())).toList();
    }
}
