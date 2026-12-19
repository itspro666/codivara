package com.backendatlas.catalog;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import java.util.List;

public interface TechnologyRepository extends JpaRepository<Technology, Long> {
    @Query("""
        select tech from Technology tech
        join tech.language lang
        where tech.active = true and lang.active = true
        order by tech.name asc
        """)
    List<Technology> findAllPublic();

    @Query("""
        select tech from Technology tech
        join tech.language lang
        where tech.active = true and lang.active = true and lang.id = :languageId
        order by tech.name asc
        """)
    List<Technology> findAllPublicByLanguageId(@Param("languageId") Long languageId);

    boolean existsByLanguage_IdAndSlugIgnoreCase(Long languageId, String slug);
}
