package com.backendatlas.question;

import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import java.util.List;
import java.util.Optional;

public interface QuestionRepository extends JpaRepository<Question, Long> {
    @Query("""
        select q from Question q join q.topic t join t.technology tech
        where q.published = true
          and (:term is null or :term = '' or lower(q.title) like lower(concat('%', :term, '%'))
               or lower(q.shortAnswer) like lower(concat('%', :term, '%'))
               or lower(q.detailedAnswer) like lower(concat('%', :term, '%'))
               or lower(q.tags) like lower(concat('%', :term, '%'))
               or lower(t.title) like lower(concat('%', :term, '%'))
               or lower(tech.name) like lower(concat('%', :term, '%'))
               or lower(tech.language.name) like lower(concat('%', :term, '%')))
          and (:technologyId is null or tech.id = :technologyId)
          and (:topicId is null or t.id = :topicId)
          and (:difficulty is null or q.difficulty = :difficulty)
        """)
    Page<Question> search(@Param("term") String term, @Param("technologyId") Long technologyId,
                          @Param("topicId") Long topicId, @Param("difficulty") Difficulty difficulty, Pageable pageable);

    Optional<Question> findByIdAndPublishedTrue(Long id);
    List<Question> findAllByTopic_IdAndPublishedTrue(Long topicId);
    List<Question> findAllByPublishedTrue();
    long countByPublishedTrue();

    @Query("select q.topic.id, count(q.id) from Question q where q.published = true group by q.topic.id")
    List<Object[]> countPublishedQuestionsByTopic();
}
