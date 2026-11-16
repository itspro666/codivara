package com.backendatlas.admin;

import com.backendatlas.common.ApiDtos.*;
import jakarta.validation.Valid;
import org.springframework.web.bind.annotation.*;
import java.util.Map;

@RestController @RequestMapping("/api/admin")
public class AdminController {
    private final AdminService service;
    public AdminController(AdminService service){this.service=service;}
    @PostMapping("/languages") public LanguageDto addLanguage(@Valid @RequestBody LanguageCreate request){return service.addLanguage(request);}
    @PostMapping("/technologies") public TechnologyDto addTechnology(@Valid @RequestBody TechnologyCreate request){return service.addTechnology(request);}
    @PostMapping("/topics") public TopicDto addTopic(@Valid @RequestBody TopicCreate request){return service.addTopic(request);}
    @PostMapping("/questions") public QuestionDto addQuestion(@Valid @RequestBody QuestionCreate request){return service.addQuestion(request);}
    @PatchMapping("/questions/{id}/publication") public Map<String,Object> publication(@PathVariable Long id,@RequestParam boolean published){
        service.setPublished(id,published);return Map.of("questionId",id,"published",published);
    }
}
