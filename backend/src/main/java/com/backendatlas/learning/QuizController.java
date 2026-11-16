package com.backendatlas.learning;

import com.backendatlas.common.ApiDtos.*;
import jakarta.validation.Valid;
import org.springframework.web.bind.annotation.*;

@RestController @RequestMapping("/api/quizzes")
public class QuizController {
    private final LearningService service;
    public QuizController(LearningService service){this.service=service;}
    @PostMapping("/start") public QuizStartResponse start(@Valid @RequestBody QuizStartRequest request){return service.startQuiz(request);}
    @PostMapping("/submit") public QuizSubmitResponse submit(@Valid @RequestBody QuizSubmitRequest request){return service.submitQuiz(request);}
}
