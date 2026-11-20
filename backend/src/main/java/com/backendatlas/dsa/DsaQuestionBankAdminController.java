package com.backendatlas.dsa;

import com.backendatlas.dsa.DsaQuestionBankService.BatchRequest;
import com.backendatlas.dsa.DsaQuestionBankService.ReviewRequest;
import com.backendatlas.dsa.DsaQuestionBankService.SemanticSignatureRequest;
import com.backendatlas.dsa.DsaQuestionBankService.IdentityRequest;
import jakarta.validation.Valid;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Size;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

/** Admin-only metadata intake and human duplicate review for DSA Arena. */
@RestController
@RequestMapping("/api/admin/dsa/question-bank")
public class DsaQuestionBankAdminController {
    private final DsaQuestionBankService service;

    public DsaQuestionBankAdminController(DsaQuestionBankService service) {
        this.service = service;
    }

    @PostMapping("/batches/dry-run")
    @ResponseStatus(HttpStatus.OK)
    public Map<String, Object> dryRun(@Valid @RequestBody BatchRequest request) {
        return service.dryRun(request);
    }

    @PostMapping("/identities/{exerciseId}")
    @ResponseStatus(HttpStatus.CREATED)
    public void registerSourceIdentity(@PathVariable long exerciseId,
                                       @Valid @RequestBody IdentityRequest request) {
        service.registerSourceIdentity(exerciseId, request);
    }

    @PostMapping("/semantic-signatures/{exerciseId}")
    @ResponseStatus(HttpStatus.CREATED)
    public void registerSemanticSignature(@PathVariable long exerciseId,
                                          @Valid @RequestBody SemanticSignatureRequest request) {
        service.registerSemanticSignature(exerciseId, request);
    }

    @GetMapping("/batches/{batchKey}")
    public Map<String, Object> batch(@PathVariable @Size(max = 120) String batchKey) {
        return service.batch(batchKey);
    }

    @GetMapping("/duplicate-reviews")
    public List<Map<String, Object>> reviewQueue(
        @RequestParam(defaultValue = "PENDING") String status,
        @RequestParam(defaultValue = "100") int limit
    ) {
        return service.reviewQueue(status, limit);
    }

    @PostMapping("/duplicate-reviews/{reviewId}/decision")
    @ResponseStatus(HttpStatus.NO_CONTENT)
    public void review(@PathVariable long reviewId, @Valid @RequestBody ReviewRequest request) {
        service.review(reviewId, request);
    }
}
