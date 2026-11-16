package com.backendatlas.learning;

import com.backendatlas.learning.AdaptiveRecommendationDtos.RecommendationDto;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import java.util.List;

@RestController
@RequestMapping("/api/learning/recommendations")
public class RecommendationController {
    private final AdaptiveRecommendationService service;

    public RecommendationController(AdaptiveRecommendationService service) {
        this.service = service;
    }

    @GetMapping
    public List<RecommendationDto> recommendations(@RequestParam(defaultValue = "6") int limit) {
        return service.recommendations(limit);
    }
}
