package com.backendatlas.config;

import org.apache.kafka.clients.admin.NewTopic;
import org.springframework.boot.autoconfigure.condition.ConditionalOnProperty;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.kafka.config.TopicBuilder;

@Configuration
@ConditionalOnProperty(prefix="app.kafka", name="enabled", havingValue="true")
public class KafkaConfig {
    @Bean NewTopic quizCompletedTopic(){return TopicBuilder.name("atlas.quiz.completed").partitions(3).replicas(1).build();}
}
