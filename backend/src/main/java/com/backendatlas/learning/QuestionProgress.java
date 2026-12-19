package com.backendatlas.learning;

import com.backendatlas.auth.AppUser;
import com.backendatlas.question.Question;
import jakarta.persistence.*;
import java.time.LocalDateTime;
import java.util.Objects;

@Entity @Table(name = "question_progress", uniqueConstraints = @UniqueConstraint(name="uk_progress_user_question", columnNames={"user_id","question_id"}))
public class QuestionProgress {
    @Id @GeneratedValue(strategy=GenerationType.IDENTITY) private Long id;
    @ManyToOne(fetch=FetchType.LAZY, optional=false) @JoinColumn(name="user_id", nullable=false) private AppUser user;
    @ManyToOne(fetch=FetchType.LAZY, optional=false) @JoinColumn(name="question_id", nullable=false) private Question question;
    @Enumerated(EnumType.STRING) @Column(nullable=false, length=20) private ProgressStatus status;
    @Column(nullable=false) private int reviewCount=0;
    @Column(nullable=false) private LocalDateTime lastReviewedAt=LocalDateTime.now();
    private LocalDateTime nextReviewAt;
    protected QuestionProgress(){}
    public QuestionProgress(AppUser user, Question question, ProgressStatus status){this.user=user;this.question=question;this.status=status;}
    public void update(ProgressStatus status, LocalDateTime nextReviewAt) {
        update(status, nextReviewAt, LocalDateTime.now());
    }
    public void update(ProgressStatus status, LocalDateTime nextReviewAt, LocalDateTime reviewedAt) {
        this.status=Objects.requireNonNull(status, "status");
        this.nextReviewAt=Objects.requireNonNull(nextReviewAt, "nextReviewAt");
        this.lastReviewedAt=Objects.requireNonNull(reviewedAt, "reviewedAt");
        this.reviewCount++;
    }
    public Long getId(){return id;} public AppUser getUser(){return user;} public Question getQuestion(){return question;}
    public ProgressStatus getStatus(){return status;} public int getReviewCount(){return reviewCount;}
    public LocalDateTime getLastReviewedAt(){return lastReviewedAt;} public LocalDateTime getNextReviewAt(){return nextReviewAt;}
}
