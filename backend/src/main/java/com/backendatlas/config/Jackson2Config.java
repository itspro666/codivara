package com.backendatlas.config;

import com.fasterxml.jackson.databind.ObjectMapper;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

/**
 * Provides the Jackson 2 mapper used by the isolated DSA runner client.
 * Spring Boot 4's default JSON integration is Jackson 3; this legacy mapper
 * is explicit and scoped to components that still use com.fasterxml.jackson.
 */
@Configuration
public class Jackson2Config {
    @Bean
    public ObjectMapper dsaJackson2ObjectMapper() {
        return new ObjectMapper();
    }
}
