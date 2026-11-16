package com.backendatlas.catalog;

import com.backendatlas.common.ApiDtos.*;
import org.springframework.web.bind.annotation.*;
import java.util.List;

@RestController @RequestMapping("/api/catalog")
public class CatalogController {
    private final CatalogService catalog;
    public CatalogController(CatalogService catalog){this.catalog=catalog;}
    @GetMapping("/languages") public List<LanguageDto> languages(){return catalog.languages();}
    @GetMapping("/technologies") public List<TechnologyDto> technologies(@RequestParam(required=false) Long languageId){return catalog.technologies(languageId);}
    @GetMapping("/topics") public List<TopicDto> topics(@RequestParam(required=false) Long technologyId){return catalog.topics(technologyId);}
}
