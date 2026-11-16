package com.backendatlas.learning;

import com.backendatlas.learning.StudyPlanDtos.GoalDto;
import com.backendatlas.learning.StudyPlanDtos.GoalUpdateRequest;
import com.backendatlas.learning.StudyPlanDtos.StudyPlanSummary;
import jakarta.validation.Valid;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/learning/study-plan")
public class StudyPlanController {
    private final StudyPlanService service;

    public StudyPlanController(StudyPlanService service) { this.service = service; }

    @GetMapping
    public StudyPlanSummary summary() { return service.getSummary(); }

    @PutMapping("/goal")
    public GoalDto updateGoal(@Valid @RequestBody GoalUpdateRequest request) { return service.updateGoal(request); }
}
