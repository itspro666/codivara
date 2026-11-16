package com.backendatlas.playground;

import com.backendatlas.playground.CodePlaygroundDtos.RunRequest;
import jakarta.validation.Valid;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import java.util.Map;

@RestController
@RequestMapping("/api/playground")
public class CodePlaygroundController {
    private final CodePlaygroundService service;

    public CodePlaygroundController(CodePlaygroundService service) { this.service = service; }

    @GetMapping("/status")
    public Map<String, Object> status() {
        return service.status();
    }

    @PostMapping("/run")
    public Map<String, Object> run(@Valid @RequestBody RunRequest request) {
        return service.run(request);
    }
}
