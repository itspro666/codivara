package com.backendatlas.dsa;

import com.backendatlas.dsa.DsaJudgeDtos.SubmitRequest;
import jakarta.validation.Valid;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

/** Learner endpoints. Every submission/history query is scoped to the authenticated account. */
@RestController
@RequestMapping("/api/dsa")
public class DsaJudgeController {
    private final DsaJudgeService service;

    public DsaJudgeController(DsaJudgeService service) { this.service = service; }

    @GetMapping("/exercises/{exerciseId}/judge-config")
    public Map<String, Object> judgeConfig(@PathVariable long exerciseId) {
        return service.learnerConfig(exerciseId);
    }

    @PostMapping("/exercises/{exerciseId}/submissions")
    @ResponseStatus(HttpStatus.CREATED)
    public Map<String, Object> submit(@PathVariable long exerciseId, @Valid @RequestBody SubmitRequest request) {
        return service.submit(exerciseId, request);
    }

    @GetMapping("/submissions/{submissionId}")
    public Map<String, Object> submission(@PathVariable String submissionId) {
        return service.submission(submissionId);
    }

    @GetMapping("/exercises/{exerciseId}/submissions")
    public List<Map<String, Object>> submissions(@PathVariable long exerciseId) {
        return service.exerciseSubmissions(exerciseId);
    }
}
