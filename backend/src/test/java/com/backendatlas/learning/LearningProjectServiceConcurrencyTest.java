package com.backendatlas.learning;

import com.backendatlas.auth.AppUser;
import com.backendatlas.auth.CurrentUserService;
import jakarta.persistence.EntityNotFoundException;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.mockito.InOrder;

import java.util.List;
import java.util.Optional;

import static com.backendatlas.learning.LearningProjectDtos.*;
import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.Mockito.*;

class LearningProjectServiceConcurrencyTest {
    private final LearningProjectRepository projects = mock(LearningProjectRepository.class);
    private final ProjectMilestoneRepository milestones = mock(ProjectMilestoneRepository.class);
    private final CurrentUserService currentUser = mock(CurrentUserService.class);
    private final AppUser user = mock(AppUser.class);
    private LearningProjectService service;

    @BeforeEach
    void setUp() {
        service = new LearningProjectService(projects, milestones, currentUser);
        when(user.getId()).thenReturn(41L);
        when(currentUser.requireUserForUpdate()).thenReturn(user);
    }

    @Test
    void projectCreationLocksAccountBeforeCheckingAndInsertingQuota() {
        when(projects.countByUser_Id(41L)).thenReturn(29L);
        LearningProject saved = project();
        when(projects.save(any(LearningProject.class))).thenReturn(saved);

        ProjectDto result = service.create(new ProjectRequest(
                "Concurrency project", "Java", null, null, null, ProjectStatus.PLANNED));

        assertNotNull(result);
        InOrder order = inOrder(currentUser, projects);
        order.verify(currentUser).requireUserForUpdate();
        order.verify(projects).countByUser_Id(41L);
        order.verify(projects).save(any(LearningProject.class));
        verify(currentUser, never()).requireUser();
    }

    @Test
    void projectCreationRejectsThirtyFirstProjectAfterTakingAccountLock() {
        when(projects.countByUser_Id(41L)).thenReturn(30L);

        assertThrows(IllegalArgumentException.class, () -> service.create(new ProjectRequest(
                "Too many", "Java", null, null, null, ProjectStatus.PLANNED)));

        verify(currentUser).requireUserForUpdate();
        verify(projects, never()).save(any(LearningProject.class));
    }

    @Test
    void milestoneCreationLocksAccountBeforeLoadingAndCheckingProjectMilestones() {
        LearningProject project = project();
        when(projects.findByIdAndUser_Id(9L, 41L)).thenReturn(Optional.of(project));

        ProjectDto result = service.addMilestone(9L, new MilestoneRequest("First milestone", null));

        assertEquals(1, result.totalMilestones());
        assertEquals(ProjectStatus.IN_PROGRESS, result.status());
        InOrder order = inOrder(currentUser, projects);
        order.verify(currentUser).requireUserForUpdate();
        order.verify(projects).findByIdAndUser_Id(9L, 41L);
    }

    @Test
    void milestoneCreationDoesNotCrossAccountBoundaryWhenProjectIsMissing() {
        when(projects.findByIdAndUser_Id(9L, 41L)).thenReturn(Optional.empty());

        assertThrows(EntityNotFoundException.class,
                () -> service.addMilestone(9L, new MilestoneRequest("First milestone", null)));

        verify(currentUser).requireUserForUpdate();
        verify(projects, never()).save(any(LearningProject.class));
    }

    private LearningProject project() {
        return new LearningProject(user, "Concurrency project", "Java", null, null, null, ProjectStatus.PLANNED);
    }
}
