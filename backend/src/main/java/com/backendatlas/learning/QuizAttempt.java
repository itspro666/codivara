package com.backendatlas.learning;

import com.backendatlas.auth.AppUser;
import com.backendatlas.catalog.Topic;
import jakarta.persistence.*;
import java.time.LocalDateTime;

@Entity @Table(name="quiz_attempts", indexes=@Index(name="idx_attempt_user_created", columnList="user_id,created_at"))
public class QuizAttempt {
    @Id @GeneratedValue(strategy=GenerationType.IDENTITY) private Long id;
    @ManyToOne(fetch=FetchType.LAZY, optional=false) @JoinColumn(name="user_id", nullable=false) private AppUser user;
    @ManyToOne(fetch=FetchType.LAZY) @JoinColumn(name="topic_id") private Topic topic;
    @Column(nullable=false, length=30) private String mode="QUIZ";
    @Column(nullable=false) private int totalQuestions;
    @Column(nullable=false) private int correctAnswers;
    @Column(nullable=false) private double scorePercent;
    @Column(nullable=false) private int durationSeconds;
    @Column(nullable=false) private LocalDateTime createdAt=LocalDateTime.now();
    protected QuizAttempt(){}
    public QuizAttempt(AppUser user, Topic topic, String mode, int totalQuestions, int correctAnswers, int durationSeconds){
        this.user=user;this.topic=topic;this.mode=mode;this.totalQuestions=totalQuestions;this.correctAnswers=correctAnswers;
        this.durationSeconds=durationSeconds;this.scorePercent=totalQuestions==0?0.0:(correctAnswers*100.0/totalQuestions);
    }
    public Long getId(){return id;} public int getTotalQuestions(){return totalQuestions;} public int getCorrectAnswers(){return correctAnswers;}
    public double getScorePercent(){return scorePercent;} public int getDurationSeconds(){return durationSeconds;}
    public LocalDateTime getCreatedAt(){return createdAt;} public String getMode(){return mode;}
}
