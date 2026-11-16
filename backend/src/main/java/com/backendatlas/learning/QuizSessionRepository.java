package com.backendatlas.learning;

import jakarta.persistence.LockModeType;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Lock;
import java.util.Optional;

public interface QuizSessionRepository extends JpaRepository<QuizSession, Long> {
    @Lock(LockModeType.PESSIMISTIC_WRITE)
    Optional<QuizSession> findByPublicIdAndUser_Id(String publicId, Long userId);
}
