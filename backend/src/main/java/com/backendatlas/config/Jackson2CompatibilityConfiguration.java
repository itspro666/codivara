package com.backendatlas.config;

import com.fasterxml.jackson.databind.ObjectMapper;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.context.annotation.Primary;

/**
 * Supplies the Jackson 2 mapper used by existing internal services.
 *
 * Spring Boot 4 uses Jackson 3 for its HTTP message-conversion stack. The
 * application still uses Jackson 2 directly for runner protocol serialization
 * and for parsing stored JSON, so that mapper must be registered explicitly.
 */
@Configuration(proxyBeanMethods = false)
public class Jackson2CompatibilityConfiguration {

    @Bean(name = "codivaraJackson2ObjectMapper")
    @Primary
    public ObjectMapper codivaraJackson2ObjectMapper() {
        return new ObjectMapper().findAndRegisterModules();
    }
}
