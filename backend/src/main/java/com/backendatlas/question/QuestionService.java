package com.backendatlas.question;

import com.backendatlas.common.ApiDtos.QuestionDto;
import org.springframework.data.domain.*;
import org.springframework.stereotype.Service;
import jakarta.persistence.EntityNotFoundException;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.http.HttpStatus;
import org.springframework.web.server.ResponseStatusException;

@Service
public class QuestionService {
    private final QuestionRepository questions;
    public QuestionService(QuestionRepository questions){this.questions=questions;}
    @Transactional(readOnly=true)
    public Page<QuestionDto> search(String term, Long technologyId, Long topicId, Difficulty difficulty, int page, int size){
        String normalizedTerm = blankToNull(term);
        if (normalizedTerm != null && normalizedTerm.length() > 120) {
            throw new ResponseStatusException(HttpStatus.BAD_REQUEST,
                    "Search term must not exceed 120 characters.");
        }
        if (page < 0) {
            throw new ResponseStatusException(HttpStatus.BAD_REQUEST, "Page index must not be negative.");
        }
        int safeSize=Math.max(1,Math.min(size,100));
        Pageable pageable=PageRequest.of(page,safeSize,Sort.by(Sort.Direction.DESC,"createdAt"));
        return questions.search(normalizedTerm,technologyId,topicId,difficulty,pageable).map(q->QuestionMapper.toDto(q,false,null));
    }
    @Transactional(readOnly=true)
    public QuestionDto get(Long id){
        Question q=questions.findPublicById(id).orElseThrow(()->new EntityNotFoundException("Question not found."));
        return QuestionMapper.toDto(q,false,null);
    }
    private String blankToNull(String s){return s==null||s.isBlank()?null:s.trim();}
}
