package com.backendatlas.question;

import jakarta.persistence.*;

@Entity @Table(name = "question_options")
public class QuestionOption {
    @Id @GeneratedValue(strategy = GenerationType.IDENTITY) private Long id;
    @ManyToOne(fetch = FetchType.LAZY, optional = false) @JoinColumn(name = "question_id", nullable = false) private Question question;
    @Column(nullable = false, length = 700) private String optionText;
    @Column(nullable = false) private boolean correct;
    @Column(nullable = false) private int sortOrder;
    protected QuestionOption() {}
    public QuestionOption(String optionText, boolean correct, int sortOrder){this.optionText=optionText;this.correct=correct;this.sortOrder=sortOrder;}
    void setQuestion(Question question){this.question=question;}
    public Long getId(){return id;} public Question getQuestion(){return question;} public String getOptionText(){return optionText;}
    public boolean isCorrect(){return correct;} public int getSortOrder(){return sortOrder;}
}
