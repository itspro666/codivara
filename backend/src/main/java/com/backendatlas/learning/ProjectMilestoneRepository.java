package com.backendatlas.learning;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.Optional;
public interface ProjectMilestoneRepository extends JpaRepository<ProjectMilestone,Long> {
    Optional<ProjectMilestone> findByIdAndProject_IdAndProject_User_Id(Long id,Long projectId,Long userId);
}
