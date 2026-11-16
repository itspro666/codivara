package com.backendatlas.learning;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import java.util.List;
public interface QuizAttemptRepository extends JpaRepository<QuizAttempt, Long> {
    List<QuizAttempt> findTop12ByUser_IdOrderByCreatedAtDesc(Long userId);
    long countByUser_Id(Long userId);
    @Query("select avg(a.scorePercent) from QuizAttempt a where a.user.id = :userId")
    Double averageScoreForUser(@Param("userId") Long userId);

    @Query("""
        select a.topic.id as topicId, sum(a.totalQuestions) as totalQuestions,
               sum(a.correctAnswers) as correctAnswers
        from QuizAttempt a
        where a.user.id = :userId and a.topic is not null
        group by a.topic.id
        """)
    List<TopicQuizPerformance> summarizeTopicPerformance(@Param("userId") Long userId);
}
