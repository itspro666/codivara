package com.backendatlas.question;

import com.backendatlas.common.ApiDtos.QuestionDto;
import org.springframework.data.domain.Page;
import org.springframework.web.bind.annotation.*;

@RestController @RequestMapping("/api/questions")
public class QuestionController {
    private final QuestionService service;
    public QuestionController(QuestionService service){this.service=service;}
    @GetMapping public Page<QuestionDto> search(@RequestParam(required=false) String search,
                                                @RequestParam(required=false) Long technologyId,
                                                @RequestParam(required=false) Long topicId,
                                                @RequestParam(required=false) Difficulty difficulty,
                                                @RequestParam(defaultValue="0") int page,
                                                @RequestParam(defaultValue="20") int size){
        return service.search(search,technologyId,topicId,difficulty,page,size);
    }
    @GetMapping("/{id}") public QuestionDto get(@PathVariable Long id){return service.get(id);}
}
