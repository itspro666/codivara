package com.backendatlas.learning;

import com.backendatlas.learning.LearningProjectDtos.*;
import jakarta.validation.Valid;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.*;
import java.util.List;

@RestController @RequestMapping("/api/learning/projects")
public class LearningProjectController {
    private final LearningProjectService service;
    public LearningProjectController(LearningProjectService service){this.service=service;}
    @GetMapping public List<ProjectDto> list(){return service.list();}
    @GetMapping("/summary") public ProjectSummary summary(){return service.summary();}
    @PostMapping @ResponseStatus(HttpStatus.CREATED) public ProjectDto create(@Valid @RequestBody ProjectRequest request){return service.create(request);}
    @PutMapping("/{id}") public ProjectDto update(@PathVariable Long id,@Valid @RequestBody ProjectRequest request){return service.update(id,request);}
    @DeleteMapping("/{id}") @ResponseStatus(HttpStatus.NO_CONTENT) public void delete(@PathVariable Long id){service.delete(id);}
    @PostMapping("/{id}/milestones") public ProjectDto addMilestone(@PathVariable Long id,@Valid @RequestBody MilestoneRequest request){return service.addMilestone(id,request);}
    @PatchMapping("/{id}/milestones/{milestoneId}") public ProjectDto updateMilestone(@PathVariable Long id,@PathVariable Long milestoneId,@Valid @RequestBody MilestoneStatusRequest request){return service.updateMilestone(id,milestoneId,request);}
    @DeleteMapping("/{id}/milestones/{milestoneId}") public ProjectDto deleteMilestone(@PathVariable Long id,@PathVariable Long milestoneId){return service.deleteMilestone(id,milestoneId);}
}
