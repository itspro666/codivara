package com.backendatlas.learning;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.boot.autoconfigure.condition.ConditionalOnProperty;
import org.springframework.kafka.annotation.KafkaListener;
import org.springframework.stereotype.Component;

@Component
@ConditionalOnProperty(prefix="app.kafka", name="enabled", havingValue="true")
public class KafkaQuizEventConsumer {
    private static final Logger log=LoggerFactory.getLogger(KafkaQuizEventConsumer.class);
    @KafkaListener(topics="atlas.quiz.completed", groupId="backend-atlas-analytics")
    public void consume(String eventJson){log.info("Analytics consumer received quiz event: {}",eventJson);}
}
