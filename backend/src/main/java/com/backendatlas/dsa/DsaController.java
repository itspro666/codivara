package com.backendatlas.dsa;

import jakarta.validation.Valid;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Pattern;
import jakarta.validation.constraints.Size;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.*;

import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api/dsa")
public class DsaController {
    private final DsaService service;

    public DsaController(DsaService service) {
        this.service = service;
    }

    @GetMapping("/categories")
    public List<Map<String, Object>> categories() {
        return service.categories();
    }

    @GetMapping("/topics")
    public List<Map<String, Object>> topics(
        @RequestParam(required = false) String category,
        @RequestParam(required = false) String level,
        @RequestParam(required = false) String q
    ) {
        return service.topics(category, level, q);
    }

    @GetMapping("/exercises")
    public List<Map<String, Object>> exercises(
        @RequestParam(required = false) String category,
        @RequestParam(required = false) String difficulty,
        @RequestParam(required = false) String q
    ) {
        return service.exerciseCatalog(category, difficulty, q);
    }

    @GetMapping("/topics/{slug}")
    public Map<String, Object> topic(@PathVariable String slug) {
        return service.topic(slug);
    }

    @GetMapping("/topics/{slug}/exercise-attempts")
    public List<Map<String, Object>> exerciseAttempts(@PathVariable String slug) {
        return service.exerciseAttempts(slug);
    }

    @GetMapping("/progress")
    public List<Map<String, Object>> progress() {
        return service.progress();
    }

    @PutMapping("/topics/{slug}/progress")
    @ResponseStatus(HttpStatus.NO_CONTENT)
    public void updateProgress(@PathVariable String slug, @Valid @RequestBody ProgressRequest request) {
        service.updateProgress(slug, request.status());
    }

    @PostMapping("/exercises/{exerciseId}/attempt")
    @ResponseStatus(HttpStatus.NO_CONTENT)
    public void recordExerciseAttempt(@PathVariable long exerciseId, @Valid @RequestBody AttemptRequest request) {
        service.recordExerciseAttempt(exerciseId, request.notes());
    }

    @GetMapping("/exercises/{exerciseId}/solution")
    public Map<String, Object> exerciseSolution(@PathVariable long exerciseId) {
        return service.exerciseSolution(exerciseId);
    }

    public record ProgressRequest(
        @NotBlank @Pattern(regexp = "IN_PROGRESS|COMPLETED") String status
    ) {}

    public record AttemptRequest(@Size(max = 1500) String notes) {}
}
