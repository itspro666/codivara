package com.backendatlas.question;

import com.backendatlas.common.ApiDtos.QuestionDto;
import org.springframework.data.domain.*;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
public class QuestionService {
    private final QuestionRepository questions;
    public QuestionService(QuestionRepository questions){this.questions=questions;}
    @Transactional(readOnly=true)
    public Page<QuestionDto> search(String term, Long technologyId, Long topicId, Difficulty difficulty, int page, int size){
        int safeSize=Math.max(1,Math.min(size,100));
        Pageable pageable=PageRequest.of(Math.max(page,0),safeSize,Sort.by(Sort.Direction.DESC,"createdAt"));
        return questions.search(blankToNull(term),technologyId,topicId,difficulty,pageable).map(q->QuestionMapper.toDto(q,false,null));
    }
    @Transactional(readOnly=true)
    public QuestionDto get(Long id){
        Question q=questions.findByIdAndPublishedTrue(id).orElseThrow(()->new IllegalArgumentException("Question not found."));
        return QuestionMapper.toDto(q,false,null);
    }
    private String blankToNull(String s){return s==null||s.isBlank()?null:s.trim();}
}
