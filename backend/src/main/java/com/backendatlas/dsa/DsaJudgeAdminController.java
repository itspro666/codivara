package com.backendatlas.dsa;

import com.backendatlas.dsa.DsaJudgeDtos.ConfigRequest;
import com.backendatlas.dsa.DsaJudgeDtos.BulkTestCaseRequest;
import com.backendatlas.dsa.DsaJudgeDtos.ConfigReviewRequest;
import com.backendatlas.dsa.DsaJudgeDtos.TestCaseRequest;
import com.backendatlas.dsa.DsaJudgeDtos.TestCaseReviewRequest;
import jakarta.validation.Valid;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.*;

import java.util.Map;

/** Administrator-only testcase authoring and judge activation. */
@RestController
@RequestMapping("/api/admin/dsa/exercises/{exerciseId}/judge")
public class DsaJudgeAdminController {
    private final DsaJudgeService service;

    public DsaJudgeAdminController(DsaJudgeService service) { this.service = service; }

    @GetMapping
    public Map<String, Object> get(@PathVariable long exerciseId) { return service.adminJudge(exerciseId); }

    @PutMapping("/config")
    public Map<String, Object> saveConfig(@PathVariable long exerciseId, @Valid @RequestBody ConfigRequest request) {
        return service.saveConfig(exerciseId, request);
    }

    @PostMapping("/test-cases")
    @ResponseStatus(HttpStatus.CREATED)
    public Map<String, Object> createTestCase(@PathVariable long exerciseId, @Valid @RequestBody TestCaseRequest request) {
        return service.createTestCase(exerciseId, request);
    }

    @PostMapping("/test-cases/import")
    public Map<String, Object> bulkImportTestCases(@PathVariable long exerciseId,
                                                    @Valid @RequestBody BulkTestCaseRequest request) {
        return service.bulkImportTestCases(exerciseId, request);
    }

    @PutMapping("/test-cases/{testCaseId}")
    public Map<String, Object> updateTestCase(@PathVariable long exerciseId, @PathVariable long testCaseId,
                                               @Valid @RequestBody TestCaseRequest request) {
        return service.updateTestCase(exerciseId, testCaseId, request);
    }

    @PostMapping("/test-cases/{testCaseId}/review")
    @ResponseStatus(HttpStatus.NO_CONTENT)
    public void reviewTestCase(@PathVariable long exerciseId, @PathVariable long testCaseId,
                               @Valid @RequestBody TestCaseReviewRequest request) {
        service.reviewTestCase(exerciseId, testCaseId, request.decision(), request.reviewNotes());
    }

    @PostMapping("/review")
    public Map<String, Object> reviewConfig(@PathVariable long exerciseId, @Valid @RequestBody ConfigReviewRequest request) {
        return service.reviewConfig(exerciseId, request);
    }
}
