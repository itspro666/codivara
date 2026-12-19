package com.backendatlas.content.importer;

import jakarta.validation.constraints.NotNull;
import org.springframework.http.MediaType;
import org.springframework.security.core.Authentication;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RequestPart;
import org.springframework.web.bind.annotation.RestController;
import org.springframework.web.multipart.MultipartFile;

import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api/admin/curriculum-imports")
public class CurriculumImportAdminController {
    private final CurriculumImportService service;

    public CurriculumImportAdminController(CurriculumImportService service) {
        this.service = service;
    }

    @PostMapping(consumes = MediaType.MULTIPART_FORM_DATA_VALUE)
    public Map<String, Object> create(
            @RequestParam @NotNull Long languageId,
            @RequestParam(required = false) Long technologyId,
            @RequestParam String sourceTitle,
            @RequestParam(required = false) String sourceEdition,
            @RequestParam(required = false, defaultValue = "LANGUAGE_REFERENCE") String contentCategory,
            @RequestParam(required = false) String languageVersion,
            @RequestPart("file") MultipartFile file) {
        return service.createImport(languageId, technologyId, sourceTitle, sourceEdition, contentCategory,
                languageVersion, file, reviewer());
    }

    @GetMapping
    public List<Map<String, Object>> list(@RequestParam(required = false) Long languageId,
                                          @RequestParam(defaultValue = "50") int limit) {
        return service.list(languageId, limit);
    }

    @GetMapping("/{id}")
    public Map<String, Object> get(@PathVariable long id) {
        return service.preview(id);
    }

    @GetMapping("/{id}/preview")
    public Map<String, Object> preview(@PathVariable long id) {
        return service.preview(id);
    }

    @PostMapping("/{id}/validate")
    public Map<String, Object> validate(@PathVariable long id) {
        return service.validate(id);
    }

    @PostMapping("/{id}/confirm")
    public Map<String, Object> confirm(@PathVariable long id) {
        return service.confirm(id);
    }

    @PostMapping("/{id}/cancel")
    public Map<String, Object> cancel(@PathVariable long id) {
        return service.cancel(id);
    }

    private String reviewer() {
        Authentication authentication = SecurityContextHolder.getContext().getAuthentication();
        if (authentication == null || !authentication.isAuthenticated() || authentication.getName() == null
                || authentication.getName().isBlank() || "anonymousUser".equals(authentication.getName())) {
            throw new org.springframework.web.server.ResponseStatusException(
                    org.springframework.http.HttpStatus.UNAUTHORIZED, "An authenticated administrator is required.");
        }
        return authentication.getName();
    }
}
