package com.backendatlas.dsa;

import jakarta.validation.Valid;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Pattern;
import jakarta.validation.constraints.Size;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

/** Administrator-only DSA review and publication workflow. */
@RestController
@RequestMapping("/api/admin/dsa")
public class DsaAdminController {
    private final DsaService service;

    public DsaAdminController(DsaService service) {
        this.service = service;
    }

    @GetMapping("/topics/{slug}/implementations")
    public List<Map<String, Object>> implementationReviewQueue(@PathVariable String slug) {
        return service.adminImplementations(slug);
    }

    @GetMapping("/topics/{slug}/review")
    public Map<String, Object> reviewPreview(@PathVariable String slug) {
        return service.adminTopicReview(slug);
    }

    @PostMapping("/topics/{slug}/sources/{sourceId}/review")
    @ResponseStatus(HttpStatus.NO_CONTENT)
    public void reviewSource(@PathVariable String slug, @PathVariable long sourceId,
                             @Valid @RequestBody SourceReviewRequest request) {
        service.reviewSource(slug, sourceId, request.exactSection(), request.reviewNotes());
    }

    @PostMapping("/topics/{slug}/resources/{resourceType}/{resourceId}/editorial-review")
    @ResponseStatus(HttpStatus.NO_CONTENT)
    public void reviewEditorial(@PathVariable String slug, @PathVariable String resourceType,
                                @PathVariable long resourceId, @Valid @RequestBody EditorialReviewRequest request) {
        service.reviewEditorial(slug, resourceType, resourceId, request.decision(), request.reviewNotes());
    }

    @PostMapping("/topics/{slug}/publish")
    public Map<String, Object> publishTopic(@PathVariable String slug) {
        return service.publishTopic(slug);
    }

    public record SourceReviewRequest(
        @NotBlank @Size(min = 4, max = 500) String exactSection,
        @NotBlank @Size(min = 12, max = 2000) String reviewNotes
    ) {}

    public record EditorialReviewRequest(
        @NotBlank @Pattern(regexp = "APPROVE|REJECT") String decision,
        @NotBlank @Size(min = 12, max = 2000) String reviewNotes
    ) {}
}
