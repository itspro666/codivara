package com.backendatlas.learning;

import com.backendatlas.common.ApiDtos.*;
import jakarta.validation.Valid;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.*;
import java.util.List;
import java.util.Map;

@RestController @RequestMapping("/api/learning")
public class LearningController {
    private final LearningService service;
    public LearningController(LearningService service){this.service=service;}
    @GetMapping("/dashboard") public DashboardSummary dashboard(){return service.dashboard();}
    @GetMapping("/progress/summary") public ProgressSummary progress(){return service.progressSummary();}
    @GetMapping("/progress/{questionId}")
    public Map<String,Object> progressStatus(@PathVariable Long questionId){
        ProgressStatus status=service.progressStatus(questionId);
        return java.util.Collections.singletonMap("status",status);
    }
    @PutMapping("/progress/{questionId}") @ResponseStatus(HttpStatus.NO_CONTENT)
    public void updateProgress(@PathVariable Long questionId,@Valid @RequestBody ProgressUpdate request){service.updateProgress(questionId,request.status());}
    @GetMapping("/revision-due") public List<QuestionDto> due(){return service.dueForReview();}
    @GetMapping("/revision-due/page")
    public org.springframework.data.domain.Page<QuestionDto> duePage(
            @RequestParam(required=false) Long topicId,
            @RequestParam(defaultValue="0") int page,
            @RequestParam(defaultValue="20") int size){
        return service.dueForReview(topicId,page,size);
    }
    @GetMapping("/bookmarks") public List<QuestionDto> bookmarks(){return service.bookmarkedQuestions();}
    @GetMapping("/bookmarks/page")
    public org.springframework.data.domain.Page<QuestionDto> bookmarkPage(
            @RequestParam(defaultValue="0") int page,
            @RequestParam(defaultValue="20") int size){
        return service.bookmarkedQuestions(page,size);
    }
    @PostMapping("/bookmarks/{questionId}") public Map<String,Object> bookmark(@PathVariable Long questionId){service.addBookmark(questionId);return Map.of("questionId",questionId,"bookmarked",true);}
    @DeleteMapping("/bookmarks/{questionId}") @ResponseStatus(HttpStatus.NO_CONTENT)
    public void removeBookmark(@PathVariable Long questionId){service.removeBookmark(questionId);}
    @GetMapping("/quiz-history") public List<AttemptDto> history(){return service.quizHistory();}
}
