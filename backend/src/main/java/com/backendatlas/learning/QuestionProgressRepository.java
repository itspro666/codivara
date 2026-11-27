package com.backendatlas.learning;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;

import java.time.LocalDateTime;
import java.util.List;
import java.util.Optional;

public interface QuestionProgressRepository extends JpaRepository<QuestionProgress, Long> {
    Optional<QuestionProgress> findByUser_IdAndQuestion_Id(Long userId, Long questionId);

    @Query("""
        select p.question.topic.id as topicId, p.status as progressStatus,
               count(p.id) as progressCount,
               sum(case when p.nextReviewAt <= :now then 1 else 0 end) as dueCount
        from QuestionProgress p
        where p.user.id = :userId and p.question.published = true
        group by p.question.topic.id, p.status
        """)
    List<TopicProgressStats> summarizeTopicProgress(@Param("userId") Long userId,
                                                    @Param("now") LocalDateTime now);

    List<QuestionProgress> findAllByUser_IdAndQuestion_PublishedTrueAndNextReviewAtLessThanEqualOrderByNextReviewAtAsc(
            Long userId, LocalDateTime now);
    long countByUser_IdAndQuestion_PublishedTrueAndStatus(Long userId, ProgressStatus status);
    long countByUser_Id(Long userId);
}
