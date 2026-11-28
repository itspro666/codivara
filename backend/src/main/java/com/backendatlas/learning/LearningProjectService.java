package com.backendatlas.learning;

import com.backendatlas.auth.AppUser;
import com.backendatlas.auth.CurrentUserService;
import jakarta.persistence.EntityNotFoundException;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;

import static com.backendatlas.learning.LearningProjectDtos.*;

@Service
public class LearningProjectService {
    private final LearningProjectRepository projects;
    private final ProjectMilestoneRepository milestones;
    private final CurrentUserService currentUser;

    public LearningProjectService(LearningProjectRepository projects,
                                  ProjectMilestoneRepository milestones,
                                  CurrentUserService currentUser) {
        this.projects = projects;
        this.milestones = milestones;
        this.currentUser = currentUser;
    }

    @Transactional(readOnly = true)
    public List<ProjectDto> list() {
        var user = currentUser.requireUser();
        return projects.findAllByUser_IdOrderByUpdatedAtDesc(user.getId()).stream()
                .map(this::toDto).toList();
    }

    @Transactional(readOnly = true)
    public ProjectSummary summary() {
        var list = list();
        return new ProjectSummary(list.size(),
                (int) list.stream().filter(p -> p.status() == ProjectStatus.IN_PROGRESS).count(),
                (int) list.stream().filter(p -> p.status() == ProjectStatus.COMPLETED).count(),
                (int) list.stream().filter(p -> p.status() == ProjectStatus.PLANNED).count(),
                list.stream().mapToInt(ProjectDto::totalMilestones).sum(),
                list.stream().mapToInt(ProjectDto::completedMilestones).sum());
    }

    @Transactional
    public ProjectDto create(ProjectRequest request) {
        // Serialize quota check + insert for this account. Without the row lock,
        // concurrent requests can both observe 29 projects and create project 30 and 31.
        AppUser user = currentUser.requireUserForUpdate();
        if (projects.countByUser_Id(user.getId()) >= 30) {
            throw new IllegalArgumentException("You can track up to 30 projects.");
        }
        var project = new LearningProject(user, clean(request.title()), clean(request.technology()),
                clean(request.description()), blankToNull(request.repositoryUrl()), request.targetDate(),
                request.status() == null ? ProjectStatus.PLANNED : request.status());
        return toDto(projects.save(project));
    }

    @Transactional
    public ProjectDto update(Long id, ProjectRequest request) {
        var project = require(id);
        project.update(clean(request.title()), clean(request.technology()), clean(request.description()),
                blankToNull(request.repositoryUrl()), request.targetDate(),
                request.status() == null ? project.getStatus() : request.status());
        return toDto(project);
    }

    @Transactional
    public void delete(Long id) {
        projects.delete(require(id));
    }

    @Transactional
    public ProjectDto addMilestone(Long id, MilestoneRequest request) {
        // Use the same account-level write lock as project creation and the interview
        // journal quota. It serializes milestone count checks for all projects owned
        // by this account, preventing concurrent requests from exceeding 100.
        AppUser user = currentUser.requireUserForUpdate();
        LearningProject project = projects.findByIdAndUser_Id(id, user.getId())
                .orElseThrow(() -> new EntityNotFoundException("Project not found."));
        if (project.getMilestones().size() >= 100) {
            throw new IllegalArgumentException("A project can have up to 100 milestones.");
        }
        project.addMilestone(new ProjectMilestone(project, clean(request.title()),
                clean(request.notes()), project.getMilestones().size()));
        if (project.getStatus() == ProjectStatus.PLANNED) {
            project.update(project.getTitle(), project.getTechnology(), project.getDescription(),
                    project.getRepositoryUrl(), project.getTargetDate(), ProjectStatus.IN_PROGRESS);
        }
        return toDto(project);
    }

    @Transactional
    public ProjectDto updateMilestone(Long projectId, Long milestoneId, MilestoneStatusRequest request) {
        var project = require(projectId);
        var milestone = milestones.findByIdAndProject_IdAndProject_User_Id(
                        milestoneId, projectId, project.getUser().getId())
                .orElseThrow(() -> new EntityNotFoundException("Milestone not found."));
        milestone.setCompleted(request.completed());
        project.touch();
        return toDto(project);
    }

    @Transactional
    public ProjectDto deleteMilestone(Long projectId, Long milestoneId) {
        var project = require(projectId);
        var milestone = milestones.findByIdAndProject_IdAndProject_User_Id(
                        milestoneId, projectId, project.getUser().getId())
                .orElseThrow(() -> new EntityNotFoundException("Milestone not found."));
        project.removeMilestone(milestone);
        return toDto(project);
    }

    private LearningProject require(Long id) {
        return projects.findByIdAndUser_Id(id, currentUser.requireUser().getId())
                .orElseThrow(() -> new EntityNotFoundException("Project not found."));
    }

    private ProjectDto toDto(LearningProject project) {
        var milestones = project.getMilestones().stream()
                .map(m -> new MilestoneDto(m.getId(), m.getTitle(), m.getNotes(), m.getSortOrder(),
                        m.isCompleted(), m.getCompletedAt()))
                .toList();
        int total = milestones.size();
        int done = (int) milestones.stream().filter(MilestoneDto::completed).count();
        return new ProjectDto(project.getId(), project.getTitle(), project.getTechnology(),
                project.getDescription(), project.getRepositoryUrl(), project.getTargetDate(),
                project.getStatus(), total, done, total == 0 ? 0 : done * 100 / total,
                project.getCreatedAt(), project.getUpdatedAt(), milestones);
    }

    private String clean(String value) {
        return value == null ? null : value.trim();
    }

    private String blankToNull(String value) {
        return value == null || value.isBlank() ? null : value.trim();
    }
}
