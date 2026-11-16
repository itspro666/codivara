package com.backendatlas.learning;

import com.backendatlas.learning.InterviewJournalDtos.*;
import jakarta.validation.Valid;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.*;
import java.util.List;

@RestController @RequestMapping("/api/learning/interview-journal")
public class InterviewJournalController {
    private final InterviewJournalService service;
    public InterviewJournalController(InterviewJournalService service){this.service=service;}
    @GetMapping public List<SessionDto> list(){return service.list();}
    @GetMapping("/summary") public Summary summary(){return service.summary();}
    @PostMapping @ResponseStatus(HttpStatus.CREATED) public SessionDto create(@Valid @RequestBody SessionRequest request){return service.create(request);}
    @PutMapping("/{id}") public SessionDto update(@PathVariable long id,@Valid @RequestBody SessionRequest request){return service.update(id,request);}
    @DeleteMapping("/{id}") @ResponseStatus(HttpStatus.NO_CONTENT) public void delete(@PathVariable long id){service.delete(id);}
}
