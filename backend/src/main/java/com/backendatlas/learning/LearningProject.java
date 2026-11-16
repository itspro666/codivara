package com.backendatlas.learning;

import com.backendatlas.auth.AppUser;
import jakarta.persistence.*;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.util.ArrayList;
import java.util.List;

@Entity
@Table(name = "learning_projects", indexes = @Index(name = "idx_learning_projects_user_updated", columnList = "user_id, updated_at"))
public class LearningProject {
    @Id @GeneratedValue(strategy = GenerationType.IDENTITY) private Long id;
    @ManyToOne(fetch = FetchType.LAZY, optional = false) @JoinColumn(name = "user_id", nullable = false) private AppUser user;
    @Column(nullable = false, length = 120) private String title;
    @Column(nullable = false, length = 80) private String technology;
    @Column(length = 1000) private String description;
    @Column(name = "repository_url", length = 500) private String repositoryUrl;
    @Column(name = "target_date") private LocalDate targetDate;
    @Enumerated(EnumType.STRING) @Column(nullable = false, length = 20) private ProjectStatus status = ProjectStatus.PLANNED;
    @Column(nullable = false) private LocalDateTime createdAt = LocalDateTime.now();
    @Column(nullable = false) private LocalDateTime updatedAt = LocalDateTime.now();
    @OneToMany(mappedBy = "project", cascade = CascadeType.ALL, orphanRemoval = true)
    @OrderBy("sortOrder ASC, id ASC") private List<ProjectMilestone> milestones = new ArrayList<>();
    protected LearningProject() {}
    public LearningProject(AppUser user, String title, String technology, String description, String repositoryUrl, LocalDate targetDate, ProjectStatus status) {
        this.user=user; this.title=title; this.technology=technology; this.description=description; this.repositoryUrl=repositoryUrl; this.targetDate=targetDate; this.status=status;
    }
    public void update(String title, String technology, String description, String repositoryUrl, LocalDate targetDate, ProjectStatus status) {
        this.title=title; this.technology=technology; this.description=description; this.repositoryUrl=repositoryUrl; this.targetDate=targetDate; this.status=status; touch();
    }
    public void addMilestone(ProjectMilestone milestone) { milestones.add(milestone); touch(); }
    public void removeMilestone(ProjectMilestone milestone) { milestones.remove(milestone); touch(); }
    public void touch() { updatedAt=LocalDateTime.now(); }
    public Long getId(){return id;} public AppUser getUser(){return user;} public String getTitle(){return title;} public String getTechnology(){return technology;}
    public String getDescription(){return description;} public String getRepositoryUrl(){return repositoryUrl;} public LocalDate getTargetDate(){return targetDate;}
    public ProjectStatus getStatus(){return status;} public LocalDateTime getCreatedAt(){return createdAt;} public LocalDateTime getUpdatedAt(){return updatedAt;} public List<ProjectMilestone> getMilestones(){return milestones;}
}
