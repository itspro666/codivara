package com.backendatlas.learning;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;
import java.util.Optional;
public interface LearningProjectRepository extends JpaRepository<LearningProject,Long> {
    List<LearningProject> findAllByUser_IdOrderByUpdatedAtDesc(Long userId);
    Optional<LearningProject> findByIdAndUser_Id(Long id,Long userId);
    long countByUser_Id(Long userId);
}
