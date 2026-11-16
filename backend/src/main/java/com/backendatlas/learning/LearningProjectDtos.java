package com.backendatlas.learning;

import jakarta.validation.constraints.*;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.util.List;

public final class LearningProjectDtos {
    private LearningProjectDtos(){}
    public record ProjectRequest(@NotBlank @Size(max=120) String title, @NotBlank @Size(max=80) String technology,
        @Size(max=1000) String description, @Pattern(regexp="^$|https?://.+", message="Repository URL must start with http:// or https://") @Size(max=500) String repositoryUrl,
        LocalDate targetDate, ProjectStatus status){}
    public record MilestoneRequest(@NotBlank @Size(max=160) String title,@Size(max=1000) String notes){}
    public record MilestoneStatusRequest(boolean completed){}
    public record MilestoneDto(Long id,String title,String notes,int sortOrder,boolean completed,LocalDateTime completedAt){}
    public record ProjectDto(Long id,String title,String technology,String description,String repositoryUrl,LocalDate targetDate,ProjectStatus status,
        int totalMilestones,int completedMilestones,int progressPercent,LocalDateTime createdAt,LocalDateTime updatedAt,List<MilestoneDto> milestones){}
    public record ProjectSummary(int totalProjects,int inProgress,int completed,int planned,int totalMilestones,int completedMilestones){}
}
