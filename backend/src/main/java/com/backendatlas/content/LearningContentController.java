package com.backendatlas.content;

import org.springframework.web.bind.annotation.*;
import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api/learning-content")
public class LearningContentController {
    private final LearningContentService service;
    public LearningContentController(LearningContentService service) { this.service = service; }
    @GetMapping("/languages") public List<Map<String,Object>> languages() { return service.languages(); }
    @GetMapping("/languages/{slug}") public Map<String,Object> language(@PathVariable String slug) { return service.language(slug); }
    @GetMapping("/languages/{slug}/topics") public List<Map<String,Object>> topics(@PathVariable String slug, @RequestParam(required=false) String level) { return service.topics(slug, level); }
    @GetMapping("/reference") public List<Map<String,Object>> references(@RequestParam(required=false) String language, @RequestParam(required=false) String topic, @RequestParam(required=false) String q) { return service.references(language, topic, q); }
    @GetMapping("/reference/{id}") public Map<String,Object> reference(@PathVariable long id) { return service.reference(id); }
    @GetMapping("/tutorials") public List<Map<String,Object>> tutorials(@RequestParam(required=false) String language, @RequestParam(required=false) String topic, @RequestParam(required=false) String q, @RequestParam(required=false) String difficulty) { return service.tutorials(language, topic, q, difficulty); }
    @GetMapping("/tutorials/{id}") public Map<String,Object> tutorial(@PathVariable long id) { return service.tutorial(id); }
    @GetMapping("/interviews") public List<Map<String,Object>> interviews(@RequestParam(required=false) String language, @RequestParam(required=false) String topic, @RequestParam(required=false) String difficulty, @RequestParam(required=false) String q) { return service.interviews(language, topic, difficulty, q); }
    @GetMapping("/interviews/{id}") public Map<String,Object> interview(@PathVariable long id) { return service.interview(id); }
}
