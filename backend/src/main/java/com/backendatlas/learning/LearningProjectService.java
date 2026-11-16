package com.backendatlas.learning;

import com.backendatlas.auth.CurrentUserService;
import jakarta.persistence.EntityNotFoundException;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import java.util.List;
import static com.backendatlas.learning.LearningProjectDtos.*;

@Service
public class LearningProjectService {
    private final LearningProjectRepository projects; private final ProjectMilestoneRepository milestones; private final CurrentUserService currentUser;
    public LearningProjectService(LearningProjectRepository projects,ProjectMilestoneRepository milestones,CurrentUserService currentUser){this.projects=projects;this.milestones=milestones;this.currentUser=currentUser;}
    @Transactional(readOnly=true) public List<ProjectDto> list(){var user=currentUser.requireUser();return projects.findAllByUser_IdOrderByUpdatedAtDesc(user.getId()).stream().map(this::toDto).toList();}
    @Transactional(readOnly=true) public ProjectSummary summary(){var list=list();return new ProjectSummary(list.size(),(int)list.stream().filter(p->p.status()==ProjectStatus.IN_PROGRESS).count(),(int)list.stream().filter(p->p.status()==ProjectStatus.COMPLETED).count(),(int)list.stream().filter(p->p.status()==ProjectStatus.PLANNED).count(),list.stream().mapToInt(ProjectDto::totalMilestones).sum(),list.stream().mapToInt(ProjectDto::completedMilestones).sum());}
    @Transactional public ProjectDto create(ProjectRequest request){var user=currentUser.requireUser();if(projects.countByUser_Id(user.getId())>=30)throw new IllegalArgumentException("You can track up to 30 projects.");var p=new LearningProject(user,clean(request.title()),clean(request.technology()),clean(request.description()),blankToNull(request.repositoryUrl()),request.targetDate(),request.status()==null?ProjectStatus.PLANNED:request.status());return toDto(projects.save(p));}
    @Transactional public ProjectDto update(Long id,ProjectRequest request){var p=require(id);p.update(clean(request.title()),clean(request.technology()),clean(request.description()),blankToNull(request.repositoryUrl()),request.targetDate(),request.status()==null?p.getStatus():request.status());return toDto(p);}
    @Transactional public void delete(Long id){projects.delete(require(id));}
    @Transactional public ProjectDto addMilestone(Long id,MilestoneRequest request){var p=require(id);if(p.getMilestones().size()>=100)throw new IllegalArgumentException("A project can have up to 100 milestones.");p.addMilestone(new ProjectMilestone(p,clean(request.title()),clean(request.notes()),p.getMilestones().size()));if(p.getStatus()==ProjectStatus.PLANNED)p.update(p.getTitle(),p.getTechnology(),p.getDescription(),p.getRepositoryUrl(),p.getTargetDate(),ProjectStatus.IN_PROGRESS);return toDto(p);}
    @Transactional public ProjectDto updateMilestone(Long projectId,Long milestoneId,MilestoneStatusRequest request){var p=require(projectId);var m=milestones.findByIdAndProject_IdAndProject_User_Id(milestoneId,projectId,p.getUser().getId()).orElseThrow(()->new EntityNotFoundException("Milestone not found."));m.setCompleted(request.completed());p.touch();return toDto(p);}
    @Transactional public ProjectDto deleteMilestone(Long projectId,Long milestoneId){var p=require(projectId);var m=milestones.findByIdAndProject_IdAndProject_User_Id(milestoneId,projectId,p.getUser().getId()).orElseThrow(()->new EntityNotFoundException("Milestone not found."));p.removeMilestone(m);return toDto(p);}
    private LearningProject require(Long id){return projects.findByIdAndUser_Id(id,currentUser.requireUser().getId()).orElseThrow(()->new EntityNotFoundException("Project not found."));}
    private ProjectDto toDto(LearningProject p){var ms=p.getMilestones().stream().map(m->new MilestoneDto(m.getId(),m.getTitle(),m.getNotes(),m.getSortOrder(),m.isCompleted(),m.getCompletedAt())).toList();int total=ms.size(),done=(int)ms.stream().filter(MilestoneDto::completed).count();return new ProjectDto(p.getId(),p.getTitle(),p.getTechnology(),p.getDescription(),p.getRepositoryUrl(),p.getTargetDate(),p.getStatus(),total,done,total==0?0:(done*100/total),p.getCreatedAt(),p.getUpdatedAt(),ms);}
    private String clean(String value){return value==null?null:value.trim();} private String blankToNull(String value){return value==null||value.isBlank()?null:value.trim();}
}
