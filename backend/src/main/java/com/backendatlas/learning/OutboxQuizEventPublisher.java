package com.backendatlas.learning;
import tools.jackson.databind.ObjectMapper;
import org.springframework.stereotype.Component;
import org.springframework.transaction.annotation.Propagation;
import org.springframework.transaction.annotation.Transactional;
import java.time.LocalDateTime;
import java.util.UUID;
@Component
public class OutboxQuizEventPublisher implements QuizEventPublisher {
    private final QuizEventOutboxRepository repository;
    private final ObjectMapper mapper;
    public OutboxQuizEventPublisher(QuizEventOutboxRepository repository, ObjectMapper mapper) {
        this.repository = repository; this.mapper = mapper;
    }
    @Override
    @Transactional(propagation = Propagation.MANDATORY)
    public void publish(QuizCompletedEvent event) {
        try {
            repository.save(new QuizEventOutbox(UUID.randomUUID().toString(), "QUIZ_COMPLETED",
                    event.attemptId(), mapper.writeValueAsString(event), LocalDateTime.now()));
        } catch (Exception ex) {
            throw new IllegalStateException("Unable to persist quiz completion event to the transactional outbox", ex);
        }
    }
}