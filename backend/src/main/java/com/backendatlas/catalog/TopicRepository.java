package com.backendatlas.catalog;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.EntityGraph;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import java.util.List;

public interface TopicRepository extends JpaRepository<Topic, Long> {
    List<Topic> findAllByTechnology_IdOrderBySortOrderAsc(Long technologyId);

    /** Resolves a topic only when its entire language/technology/topic catalogue path is public. */
    @Query("""
        select t from Topic t
        join t.technology tech join tech.language lang
        where t.id = :topicId and t.active = true and tech.active = true and lang.active = true
        """)
    java.util.Optional<Topic> findPublicById(@Param("topicId") Long topicId);

    @EntityGraph(attributePaths = "technology")
    @Query("""
        select t from Topic t
        join t.technology tech join tech.language lang
        where t.active = true and tech.active = true and lang.active = true
        order by t.title asc
        """)
    List<Topic> findAllPublic();

    @Query("""
        select t from Topic t
        join t.technology tech join tech.language lang
        where t.active = true and tech.active = true and lang.active = true
          and tech.id = :technologyId
        order by t.sortOrder asc
        """)
    List<Topic> findAllPublicByTechnologyId(@Param("technologyId") Long technologyId);

    boolean existsByTechnology_IdAndSlugIgnoreCase(Long technologyId, String slug);
}
