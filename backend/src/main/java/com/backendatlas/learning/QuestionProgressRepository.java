package com.backendatlas.learning;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.EntityGraph;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;

import java.time.LocalDateTime;
import java.util.List;
import java.util.Optional;

public interface QuestionProgressRepository extends JpaRepository<QuestionProgress, Long> {
    Optional<QuestionProgress> findByUser_IdAndQuestion_Id(Long userId, Long questionId);

    /** Fetches progress for a bounded question set in one query (e.g. bookmark pages). */
    List<QuestionProgress> findAllByUser_IdAndQuestion_IdIn(Long userId, List<Long> questionIds);

    @Query("""
        select p.question.topic.id as topicId, p.status as progressStatus,
               count(p.id) as progressCount,
               sum(case when p.nextReviewAt <= :now then 1 else 0 end) as dueCount
        from QuestionProgress p
        join p.question q join q.topic t join t.technology tech join tech.language lang
        where p.user.id = :userId and q.published = true
          and t.active = true and tech.active = true and lang.active = true
        group by p.question.topic.id, p.status
        """)
    List<TopicProgressStats> summarizeTopicProgress(@Param("userId") Long userId,
                                                    @Param("now") LocalDateTime now);

    @EntityGraph(attributePaths = {"question.topic.technology.language"})
    @Query("""
        select p from QuestionProgress p
        join p.question q join q.topic t join t.technology tech join tech.language lang
        where p.user.id = :userId and q.published = true
          and t.active = true and tech.active = true and lang.active = true
          and p.nextReviewAt <= :now
        order by p.nextReviewAt asc, p.id asc
        """)
    List<QuestionProgress> findDuePublicProgress(@Param("userId") Long userId, @Param("now") LocalDateTime now);

    @EntityGraph(attributePaths = {"question.topic.technology.language"})
    @Query("""
        select p from QuestionProgress p
        join p.question q join q.topic t join t.technology tech join tech.language lang
        where p.user.id = :userId and q.published = true
          and t.active = true and tech.active = true and lang.active = true
          and p.nextReviewAt <= :now
          and (:topicId is null or t.id = :topicId)
        order by p.nextReviewAt asc, p.id asc
        """)
    org.springframework.data.domain.Page<QuestionProgress> findDuePublicProgressPage(
            @Param("userId") Long userId, @Param("now") LocalDateTime now,
            @Param("topicId") Long topicId, org.springframework.data.domain.Pageable pageable);

    @Query("""
        select count(p.id) from QuestionProgress p
        join p.question q join q.topic t join t.technology tech join tech.language lang
        where p.user.id = :userId and q.published = true
          and t.active = true and tech.active = true and lang.active = true
          and p.nextReviewAt <= :now
        """)
    long countDuePublicProgress(@Param("userId") Long userId, @Param("now") LocalDateTime now);

    @Query("""
        select count(p.id) from QuestionProgress p
        join p.question q join q.topic t join t.technology tech join tech.language lang
        where p.user.id = :userId and q.published = true
          and t.active = true and tech.active = true and lang.active = true
          and p.status = :status
        """)
    long countPublicProgressByStatus(@Param("userId") Long userId, @Param("status") ProgressStatus status);

    long countByUser_Id(Long userId);
}
