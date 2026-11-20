package com.backendatlas.dsa;
import com.backendatlas.dsa.DsaProblemAuthoringService.ContentRequest;
import com.backendatlas.dsa.DsaProblemAuthoringService.ReviewRequest;
import jakarta.validation.Valid;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.*;
import java.util.List;
import java.util.Map;
@RestController
@RequestMapping("/api/admin/dsa/problem-authoring")
public class DsaProblemAuthoringAdminController{
 private final DsaProblemAuthoringService service;
 public DsaProblemAuthoringAdminController(DsaProblemAuthoringService service){this.service=service;}
 @PostMapping("/from-candidate/{reviewId}") @ResponseStatus(HttpStatus.CREATED)
 public Map<String,Object>create(@PathVariable long reviewId){return service.createDraft(reviewId);}
 @GetMapping public List<Map<String,Object>>list(@RequestParam(required=false)String status,@RequestParam(defaultValue="100")int limit){return service.list(status,limit);}
 @GetMapping("/{draftId}")public Map<String,Object>get(@PathVariable long draftId){return service.getDraft(draftId);}
 @PutMapping("/{draftId}/content")public Map<String,Object>save(@PathVariable long draftId,@Valid @RequestBody ContentRequest request){return service.saveContent(draftId,request);}
 @PostMapping("/{draftId}/review")public Map<String,Object>review(@PathVariable long draftId,@Valid @RequestBody ReviewRequest request){return service.review(draftId,request);}
}