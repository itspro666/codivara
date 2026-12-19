package com.backendatlas.learning;
import org.apache.kafka.clients.producer.RecordMetadata;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.boot.autoconfigure.condition.ConditionalOnProperty;
import org.springframework.kafka.core.KafkaTemplate;
import org.springframework.scheduling.annotation.Scheduled;
import org.springframework.stereotype.Component;
import org.springframework.transaction.annotation.Transactional;
import java.time.LocalDateTime;
import java.util.List;
import java.util.concurrent.TimeUnit;
@Component
@ConditionalOnProperty(prefix="app.kafka", name="enabled", havingValue="true")
public class KafkaQuizEventPublisher {
    private static final Logger log=LoggerFactory.getLogger(KafkaQuizEventPublisher.class);
    private static final String TOPIC="atlas.quiz.completed";
    private final KafkaTemplate<String,String> kafka;
    private final QuizEventOutboxRepository repository;
    public KafkaQuizEventPublisher(KafkaTemplate<String,String> kafka,QuizEventOutboxRepository repository) {
        this.kafka=kafka; this.repository=repository;
    }
    @Scheduled(fixedDelayString="${app.kafka.outbox.poll-interval-ms:5000}")
    @Transactional
    public void dispatchPendingEvents() {
        List<QuizEventOutbox> pending=repository.findPendingForUpdate(
            LocalDateTime.now(),org.springframework.data.domain.PageRequest.of(0,10));
        for(QuizEventOutbox event:pending) {
            try {
                var result=kafka.send(TOPIC,event.getEventId(),event.getPayload()).get(5,TimeUnit.SECONDS);
                RecordMetadata metadata=result.getRecordMetadata();
                event.markPublished(LocalDateTime.now());
                log.debug("Published outbox event {} to Kafka partition {} offset {}",
                    event.getEventId(),metadata.partition(),metadata.offset());
            } catch(Exception failure) {
                event.markFailed(LocalDateTime.now(),failure);
                log.warn("Kafka outbox delivery failed for event {}; retry scheduled (attempt {})",
                    event.getEventId(),event.getAttempts());
                if(failure instanceof InterruptedException) {
                    Thread.currentThread().interrupt();
                    break;
                }
            }
        }
    }

    @Scheduled(cron="${app.kafka.outbox.retention-cron:0 30 3 * * *}")
    @Transactional
    public void prunePublishedEvents() {
        int deleted = repository.deletePublishedBefore(LocalDateTime.now().minusDays(30));
        if (deleted > 0) log.info("Pruned {} published quiz outbox events older than 30 days", deleted);
    }

}