package com.backendatlas.learning;
import jakarta.persistence.*;
import java.time.LocalDateTime;
@Entity
@Table(name="quiz_event_outbox",
    uniqueConstraints=@UniqueConstraint(name="uk_quiz_event_outbox_event_id", columnNames="event_id"),
    indexes=@Index(name="idx_quiz_event_outbox_pending", columnList="published_at,next_attempt_at,id"))
public class QuizEventOutbox {
    @Id @GeneratedValue(strategy=GenerationType.IDENTITY) private Long id;
    @Column(name="event_id", nullable=false, length=36, unique=true, columnDefinition="char(36)") private String eventId;
    @Column(name="event_type", nullable=false, length=100) private String eventType;
    @Column(name="aggregate_id", nullable=false) private Long aggregateId;
    @Column(nullable=false, columnDefinition="json") private String payload;
    @Column(nullable=false) private int attempts;
    @Column(name="next_attempt_at", nullable=false) private LocalDateTime nextAttemptAt;
    @Column(name="created_at", nullable=false) private LocalDateTime createdAt;
    @Column(name="published_at") private LocalDateTime publishedAt;
    @Column(name="last_error", length=1000) private String lastError;
    protected QuizEventOutbox() {}
    public QuizEventOutbox(String eventId,String eventType,Long aggregateId,String payload,LocalDateTime now) {
        this.eventId=eventId; this.eventType=eventType; this.aggregateId=aggregateId;
        this.payload=payload; this.createdAt=now; this.nextAttemptAt=now;
    }
    public Long getId(){return id;} public String getEventId(){return eventId;}
    public String getPayload(){return payload;} public String getEventType(){return eventType;} public Long getAggregateId(){return aggregateId;} public int getAttempts(){return attempts;} public LocalDateTime getCreatedAt(){return createdAt;}
    public void markPublished(LocalDateTime now){publishedAt=now;lastError=null;}
    public LocalDateTime getNextAttemptAt(){return nextAttemptAt;} public String getLastError(){return lastError;}
    public void markFailed(LocalDateTime now,Exception failure){
        attempts++;
        long delay=Math.min(900L,5L << Math.min(attempts-1,8));
        nextAttemptAt=now.plusSeconds(delay);
        lastError=failure.getClass().getSimpleName();
    }
}