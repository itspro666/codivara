package com.backendatlas.learning;

import com.backendatlas.question.Question;
import com.backendatlas.question.QuestionOption;
import jakarta.persistence.*;

@Entity @Table(name="quiz_attempt_answers")
public class QuizAttemptAnswer {
    @Id @GeneratedValue(strategy=GenerationType.IDENTITY) private Long id;
    @ManyToOne(fetch=FetchType.LAZY, optional=false) @JoinColumn(name="attempt_id", nullable=false) private QuizAttempt attempt;
    @ManyToOne(fetch=FetchType.LAZY, optional=false) @JoinColumn(name="question_id", nullable=false) private Question question;
    @ManyToOne(fetch=FetchType.LAZY) @JoinColumn(name="selected_option_id") private QuestionOption selectedOption;
    @Column(nullable=false) private boolean correct;
    protected QuizAttemptAnswer(){}
    public QuizAttemptAnswer(QuizAttempt attempt, Question question, QuestionOption selectedOption, boolean correct){
        this.attempt=attempt;this.question=question;this.selectedOption=selectedOption;this.correct=correct;
    }
}
