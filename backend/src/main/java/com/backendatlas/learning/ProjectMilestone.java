package com.backendatlas.learning;

import jakarta.persistence.*;
import java.time.LocalDateTime;

@Entity @Table(name="learning_project_milestones")
public class ProjectMilestone {
    @Id @GeneratedValue(strategy=GenerationType.IDENTITY) private Long id;
    @ManyToOne(fetch=FetchType.LAZY, optional=false) @JoinColumn(name="project_id", nullable=false) private LearningProject project;
    @Column(nullable=false, length=160) private String title;
    @Column(length=1000) private String notes;
    @Column(name="sort_order", nullable=false) private int sortOrder;
    @Column(nullable=false) private boolean completed=false;
    @Column(name="completed_at") private LocalDateTime completedAt;
    protected ProjectMilestone(){}
    public ProjectMilestone(LearningProject project,String title,String notes,int sortOrder){this.project=project;this.title=title;this.notes=notes;this.sortOrder=sortOrder;}
    public void update(String title,String notes){this.title=title;this.notes=notes;}
    public void setCompleted(boolean value){completed=value;completedAt=value?LocalDateTime.now():null;}
    public Long getId(){return id;} public String getTitle(){return title;} public String getNotes(){return notes;} public int getSortOrder(){return sortOrder;} public boolean isCompleted(){return completed;} public LocalDateTime getCompletedAt(){return completedAt;}
}
