package com.backendatlas.question;

import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import java.util.List;
import java.util.Optional;

public interface QuestionRepository extends JpaRepository<Question, Long> {
    /**
     * Public question visibility follows the full catalogue hierarchy. Deactivating
     * a topic, technology or language hides its questions without deleting history.
     */
    @Query("""
        select q from Question q
        join q.topic t
        join t.technology tech
        join tech.language lang
        where q.published = true
          and t.active = true and tech.active = true and lang.active = true
          and (:term is null or :term = '' or lower(q.title) like lower(concat('%', :term, '%'))
               or lower(q.shortAnswer) like lower(concat('%', :term, '%'))
               or lower(q.detailedAnswer) like lower(concat('%', :term, '%'))
               or lower(q.tags) like lower(concat('%', :term, '%'))
               or lower(t.title) like lower(concat('%', :term, '%'))
               or lower(tech.name) like lower(concat('%', :term, '%'))
               or lower(lang.name) like lower(concat('%', :term, '%')))
          and (:technologyId is null or tech.id = :technologyId)
          and (:topicId is null or t.id = :topicId)
          and (:difficulty is null or q.difficulty = :difficulty)
        """)
    Page<Question> search(@Param("term") String term, @Param("technologyId") Long technologyId,
                          @Param("topicId") Long topicId, @Param("difficulty") Difficulty difficulty, Pageable pageable);

    @Query("""
        select q from Question q join q.topic t join t.technology tech join tech.language lang
        where q.id = :id and q.published = true
          and t.active = true and tech.active = true and lang.active = true
        """)
    Optional<Question> findPublicById(@Param("id") Long id);

    @Query("""
        select q from Question q join q.topic t join t.technology tech join tech.language lang
        where t.id = :topicId and q.published = true
          and t.active = true and tech.active = true and lang.active = true
        """)
    List<Question> findAllPublicByTopicId(@Param("topicId") Long topicId);

    @Query("""
        select q from Question q join q.topic t join t.technology tech join tech.language lang
        where q.published = true
          and t.active = true and tech.active = true and lang.active = true
        """)
    List<Question> findAllPublic();

    /**
     * Bounded quiz candidate retrieval. Quiz generation must never hydrate the
     * entire published question bank into application memory.
     */
    @Query("""
        select q from Question q
        join q.topic t join t.technology tech join tech.language lang
        where q.published = true and q.questionType = 'MCQ'
          and size(q.options) >= 2
          and (select count(o) from QuestionOption o where o.question = q and o.correct = true) = 1
          and t.active = true and tech.active = true and lang.active = true
        """)
    Page<Question> findPublicMcqCandidates(Pageable pageable);

    @Query("""
        select q from Question q
        join q.topic t join t.technology tech join tech.language lang
        where q.published = true and q.questionType = 'MCQ'
          and size(q.options) >= 2
          and (select count(o) from QuestionOption o where o.question = q and o.correct = true) = 1
          and t.id = :topicId
          and t.active = true and tech.active = true and lang.active = true
        """)
    Page<Question> findPublicMcqCandidatesByTopicId(@Param("topicId") Long topicId, Pageable pageable);

    @Query("""
        select count(q.id) from Question q
        join q.topic t join t.technology tech join tech.language lang
        where q.published = true
          and t.active = true and tech.active = true and lang.active = true
        """)
    long countPublic();

    @Query("""
        select q.topic.id, count(q.id) from Question q
        join q.topic t join t.technology tech join tech.language lang
        where q.published = true
          and t.active = true and tech.active = true and lang.active = true
        group by q.topic.id
        """)
    List<Object[]> countPublishedQuestionsByTopic();
}
