package com.backendatlas.config;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.ApplicationArguments;
import org.springframework.boot.ApplicationRunner;
import org.springframework.core.env.Environment;
import org.springframework.core.env.Profiles;
import org.springframework.stereotype.Component;

import java.nio.charset.StandardCharsets;
import java.net.URI;
import java.util.Arrays;

/** Fails closed when the production profile is started with known local credentials or origins. */
@Component
public class ProductionSecurityGuard implements ApplicationRunner {
    static final String LOCAL_JWT_SECRET = "BackendAtlas-Local-Development-Secret-Change-Before-Production-2026";
    static final String LOCAL_ADMIN_PASSWORD = "ChangeMe#2026";
    static final String LOCAL_ADMIN_EMAIL = "admin@backendatlas.local";
    static final String LOCAL_DB_PASSWORD = "atlas_local_password";

    private final Environment environment;
    private final String jwtSecret;
    private final String adminPassword;
    private final String adminEmail;
    private final String databasePassword;
    private final String allowedOrigins;

    public ProductionSecurityGuard(Environment environment,
            @Value("${app.jwt.secret}") String jwtSecret,
            @Value("${app.admin.password}") String adminPassword,
            @Value("${app.admin.email}") String adminEmail,
            @Value("${spring.datasource.password}") String databasePassword,
            @Value("${app.cors.allowed-origins}") String allowedOrigins) {
        this.environment = environment;
        this.jwtSecret = jwtSecret;
        this.adminPassword = adminPassword;
        this.adminEmail = adminEmail;
        this.databasePassword = databasePassword;
        this.allowedOrigins = allowedOrigins;
    }

    @Override
    public void run(ApplicationArguments args) {
        if (environment.acceptsProfiles(Profiles.of("prod", "production"))) {
            validateProductionConfiguration(jwtSecret, adminPassword, adminEmail, databasePassword, allowedOrigins);
        }
    }

    static void validateProductionConfiguration(String jwtSecret, String adminPassword, String adminEmail,
            String databasePassword, String allowedOrigins) {
        if (jwtSecret == null || jwtSecret.getBytes(StandardCharsets.UTF_8).length < 32
                || LOCAL_JWT_SECRET.equals(jwtSecret)) {
            throw new IllegalStateException("Production requires a unique JWT_SECRET of at least 32 UTF-8 bytes.");
        }
        if (adminPassword == null || adminPassword.length() < 16
                || LOCAL_ADMIN_PASSWORD.equals(adminPassword)) {
            throw new IllegalStateException("Production requires a unique ADMIN_PASSWORD of at least 16 characters.");
        }
        if (!isSafeProductionAdminEmail(adminEmail)) {
            throw new IllegalStateException("Production requires an ADMIN_EMAIL on a valid non-local domain.");
        }
        if (databasePassword == null || databasePassword.length() < 16
                || LOCAL_DB_PASSWORD.equals(databasePassword)) {
            throw new IllegalStateException("Production requires a unique database password of at least 16 characters.");
        }
        boolean hasUnsafeOrigin = allowedOrigins == null || allowedOrigins.isBlank()
                || Arrays.stream(allowedOrigins.split(",", -1)).map(String::trim)
                        .anyMatch(origin -> !isSafeProductionOrigin(origin));
        if (hasUnsafeOrigin) {
            throw new IllegalStateException("Production CORS origins must be explicit HTTPS application origins; local and wildcard origins are forbidden.");
        }
    }

    private static boolean isSafeProductionAdminEmail(String value) {
        if (value == null || value.isBlank() || LOCAL_ADMIN_EMAIL.equalsIgnoreCase(value.trim())) return false;
        String email = value.trim().toLowerCase(java.util.Locale.ROOT);
        int at = email.indexOf('@');
        if (at <= 0 || at != email.lastIndexOf('@') || at == email.length() - 1) return false;
        String localPart = email.substring(0, at);
        String domain = email.substring(at + 1);
        return !localPart.isBlank() && !localPart.chars().anyMatch(Character::isWhitespace)
                && domain.contains(".") && !domain.startsWith(".") && !domain.endsWith(".")
                && !domain.equals("localhost") && !domain.endsWith(".localhost")
                && !domain.equals("local") && !domain.endsWith(".local")
                && !domain.matches("\\d{1,3}(?:\\.\\d{1,3}){3}") && !domain.contains(":");
    }

    private static boolean isSafeProductionOrigin(String value) {
        if (value == null || value.isBlank() || value.equals("*")) return false;
        try {
            URI uri = URI.create(value);
            String host = uri.getHost();
            if (host == null) return false;
            String normalizedHost = host.toLowerCase(java.util.Locale.ROOT);
            boolean ipLiteral = normalizedHost.startsWith("[")
                    || normalizedHost.matches("\\d{1,3}(?:\\.\\d{1,3}){3}")
                    || normalizedHost.contains(":");
            return "https".equalsIgnoreCase(uri.getScheme()) && !ipLiteral
                    && normalizedHost.contains(".") && !normalizedHost.startsWith(".")
                    && !normalizedHost.endsWith(".")
                    && uri.getUserInfo() == null && uri.getRawQuery() == null && uri.getRawFragment() == null
                    && (uri.getRawPath() == null || uri.getRawPath().isEmpty())
                    && !normalizedHost.equals("localhost") && !normalizedHost.endsWith(".localhost")
                    && !normalizedHost.equals("local") && !normalizedHost.endsWith(".local");
        } catch (IllegalArgumentException ex) {
            return false;
        }
    }
}
