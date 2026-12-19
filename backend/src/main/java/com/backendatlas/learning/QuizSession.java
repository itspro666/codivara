package com.backendatlas.learning;

import com.backendatlas.auth.AppUser;
import com.backendatlas.catalog.Topic;
import jakarta.persistence.*;
import java.time.Duration;
import java.time.LocalDateTime;
import java.util.Objects;
import java.util.ArrayList;
import java.util.List;

@Entity
@Table(name = "quiz_sessions",
        uniqueConstraints = @UniqueConstraint(name = "uk_quiz_session_public_id", columnNames = "public_id"),
        indexes = @Index(name = "idx_quiz_session_user_expiry", columnList = "user_id,expires_at"))
public class QuizSession {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(name = "public_id", nullable = false, length = 36)
    private String publicId;

    @ManyToOne(fetch = FetchType.LAZY, optional = false)
    @JoinColumn(name = "user_id", nullable = false)
    private AppUser user;

    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "topic_id")
    private Topic topic;

    @Column(name = "created_at", nullable = false)
    private LocalDateTime createdAt = LocalDateTime.now();

    @Column(name = "expires_at", nullable = false)
    private LocalDateTime expiresAt;

    @Column(name = "submitted_at")
    private LocalDateTime submittedAt;

    @ElementCollection(fetch = FetchType.LAZY)
    @CollectionTable(name = "quiz_session_questions", joinColumns = @JoinColumn(name = "session_id", nullable = false))
    @OrderColumn(name = "question_order")
    @Column(name = "question_id", nullable = false)
    private List<Long> questionIds = new ArrayList<>();

    protected QuizSession() {}

    public QuizSession(String publicId, AppUser user, Topic topic, List<Long> questionIds, LocalDateTime expiresAt) {
        this(publicId, user, topic, questionIds, expiresAt, LocalDateTime.now());
    }

    QuizSession(String publicId, AppUser user, Topic topic, List<Long> questionIds,
                LocalDateTime expiresAt, LocalDateTime createdAt) {
        this.publicId = publicId;
        this.user = user;
        this.topic = topic;
        this.questionIds = new ArrayList<>(questionIds);
        this.expiresAt = expiresAt;
        this.createdAt = Objects.requireNonNull(createdAt, "createdAt");
    }

    static final int MAX_RECORDED_DURATION_SECONDS = 7200;

    /** Returns server-measured elapsed time, bounded to the accepted session duration. */
    int elapsedDurationSeconds(LocalDateTime submittedAt) {
        long elapsed = Duration.between(createdAt, Objects.requireNonNull(submittedAt, "submittedAt")).getSeconds();
        return (int) Math.max(0, Math.min(elapsed, MAX_RECORDED_DURATION_SECONDS));
    }

    public String getPublicId() { return publicId; }
    public AppUser getUser() { return user; }
    public Topic getTopic() { return topic; }
    public LocalDateTime getExpiresAt() { return expiresAt; }
    public LocalDateTime getSubmittedAt() { return submittedAt; }
    public List<Long> getQuestionIds() { return List.copyOf(questionIds); }
    public void markSubmitted(LocalDateTime submittedAt) { this.submittedAt = Objects.requireNonNull(submittedAt, "submittedAt"); }
}
