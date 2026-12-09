package com.backendatlas.learning;
import jakarta.persistence.LockModeType;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Lock;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import java.time.LocalDateTime;
import java.util.List;
public interface QuizEventOutboxRepository extends JpaRepository<QuizEventOutbox,Long> {
    @Lock(LockModeType.PESSIMISTIC_WRITE)
    @Query("""
        select event from QuizEventOutbox event
        where event.publishedAt is null and event.nextAttemptAt <= :now
        order by event.createdAt asc, event.id asc
        """)
    List<QuizEventOutbox> findPendingForUpdate(@Param("now") LocalDateTime now, Pageable pageable);
    long countByPublishedAtIsNull();

    @Query("select min(event.createdAt) from QuizEventOutbox event where event.publishedAt is null")
    java.util.Optional<LocalDateTime> findOldestPendingCreatedAt();

    @org.springframework.data.jpa.repository.Modifying
    @Query(value = "DELETE FROM quiz_event_outbox WHERE published_at IS NOT NULL AND published_at < :cutoff ORDER BY published_at ASC LIMIT 1000", nativeQuery = true)
    int deletePublishedBefore(@Param("cutoff") LocalDateTime cutoff);
}