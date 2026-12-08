package com.backendatlas.question;

import com.backendatlas.catalog.Topic;
import jakarta.persistence.*;
import org.hibernate.annotations.BatchSize;
import java.time.LocalDateTime;
import java.util.ArrayList;
import java.util.List;

@Entity @Table(name = "questions", indexes = {
        @Index(name = "idx_questions_topic_published", columnList = "topic_id,published"),
        @Index(name = "idx_questions_difficulty", columnList = "difficulty")
})
public class Question {
    @Id @GeneratedValue(strategy = GenerationType.IDENTITY) private Long id;
    @ManyToOne(fetch = FetchType.LAZY, optional = false) @JoinColumn(name = "topic_id", nullable = false) private Topic topic;
    @Column(nullable = false, length = 500) private String title;
    @Enumerated(EnumType.STRING) @Column(nullable = false, length = 20) private Difficulty difficulty;
    @Column(nullable = false, length = 30) private String experienceLevel = "FRESHER";
    @Column(nullable = false, length = 30) private String questionType = "TEXT";
    @Column(nullable = false, columnDefinition = "TEXT") private String shortAnswer;
    @Column(nullable = false, columnDefinition = "LONGTEXT") private String detailedAnswer;
    @Column(columnDefinition = "LONGTEXT") private String codeExample;
    @Column(length = 80) private String codeLanguage;
    @Column(columnDefinition = "TEXT") private String realWorldExample;
    @Column(columnDefinition = "TEXT") private String commonMistakes;
    @Column(columnDefinition = "TEXT") private String followUpQuestions;
    @Column(columnDefinition = "TEXT") private String officialResources;
    @Column(columnDefinition = "TEXT") private String tags;
    @Column(nullable = false) private boolean published = true;
    @Column(nullable = false) private LocalDateTime createdAt = LocalDateTime.now();
    @Column(nullable = false) private LocalDateTime updatedAt = LocalDateTime.now();
    @BatchSize(size = 50)
    @OneToMany(mappedBy = "question", cascade = CascadeType.ALL, orphanRemoval = true, fetch = FetchType.LAZY)
    @OrderBy("sortOrder ASC") private List<QuestionOption> options = new ArrayList<>();

    protected Question() {}
    public Question(Topic topic, String title, Difficulty difficulty, String experienceLevel, String questionType,
                    String shortAnswer, String detailedAnswer, String codeExample, String codeLanguage,
                    String realWorldExample, String commonMistakes, String followUpQuestions,
                    String officialResources, String tags, boolean published) {
        this.topic=topic; this.title=title; this.difficulty=difficulty; this.experienceLevel=experienceLevel;
        this.questionType=questionType; this.shortAnswer=shortAnswer; this.detailedAnswer=detailedAnswer;
        this.codeExample=codeExample; this.codeLanguage=codeLanguage; this.realWorldExample=realWorldExample;
        this.commonMistakes=commonMistakes; this.followUpQuestions=followUpQuestions;
        this.officialResources=officialResources; this.tags=tags; this.published=published;
    }
    public void addOption(QuestionOption option){ options.add(option); option.setQuestion(this); }
    public void setPublished(boolean published){this.published=published; this.updatedAt=LocalDateTime.now();}
    public Long getId(){return id;} public Topic getTopic(){return topic;} public String getTitle(){return title;}
    public Difficulty getDifficulty(){return difficulty;} public String getExperienceLevel(){return experienceLevel;}
    public String getQuestionType(){return questionType;} public String getShortAnswer(){return shortAnswer;}
    public String getDetailedAnswer(){return detailedAnswer;} public String getCodeExample(){return codeExample;}
    public String getCodeLanguage(){return codeLanguage;} public String getRealWorldExample(){return realWorldExample;}
    public String getCommonMistakes(){return commonMistakes;} public String getFollowUpQuestions(){return followUpQuestions;}
    public String getOfficialResources(){return officialResources;} public String getTags(){return tags;}
    public boolean isPublished(){return published;} public LocalDateTime getCreatedAt(){return createdAt;}
    public List<QuestionOption> getOptions(){return options;}
}
