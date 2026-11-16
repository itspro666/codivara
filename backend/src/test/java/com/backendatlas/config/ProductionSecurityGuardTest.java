package com.backendatlas.config;

import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

class ProductionSecurityGuardTest {
    private static final String JWT = "unique-production-jwt-secret-with-more-than-32-bytes";
    private static final String ADMIN = "A-strong-production-admin-password-2026";
    private static final String ADMIN_EMAIL = "codivara-admin@example.com";
    private static final String DB = "a-strong-production-database-password";
    private static final String ORIGINS = "https://app.example.com,https://admin.example.com";

    @Test
    void acceptsUniqueCredentialsAndExplicitHttpsOrigins() {
        assertDoesNotThrow(() -> ProductionSecurityGuard.validateProductionConfiguration(JWT, ADMIN, ADMIN_EMAIL, DB, ORIGINS));
    }

    @Test
    void rejectsKnownLocalJwtSecret() {
        assertThrows(IllegalStateException.class, () -> ProductionSecurityGuard.validateProductionConfiguration(
                ProductionSecurityGuard.LOCAL_JWT_SECRET, ADMIN, ADMIN_EMAIL, DB, ORIGINS));
    }

    @Test
    void rejectsKnownLocalAdminAndDatabasePasswords() {
        assertThrows(IllegalStateException.class, () -> ProductionSecurityGuard.validateProductionConfiguration(
                JWT, ProductionSecurityGuard.LOCAL_ADMIN_PASSWORD, ADMIN_EMAIL, DB, ORIGINS));
        assertThrows(IllegalStateException.class, () -> ProductionSecurityGuard.validateProductionConfiguration(
                JWT, ADMIN, ADMIN_EMAIL, ProductionSecurityGuard.LOCAL_DB_PASSWORD, ORIGINS));
    }

    @Test
    void rejectsLocalAdministratorEmail() {
        assertThrows(IllegalStateException.class, () -> ProductionSecurityGuard.validateProductionConfiguration(
                JWT, ADMIN, ProductionSecurityGuard.LOCAL_ADMIN_EMAIL, DB, ORIGINS));
    }

    @Test
    void rejectsLocalAndNonPublicAdministratorEmailDomains() {
        for (String email : new String[]{"admin@localhost", "admin@internal", "admin@service.localhost",
                "admin@company.local", "admin@127.0.0.1", "admin@192.168.1.5", "admin@@example.com", "@example.com"}) {
            assertThrows(IllegalStateException.class, () -> ProductionSecurityGuard.validateProductionConfiguration(
                    JWT, ADMIN, email, DB, ORIGINS));
        }
    }

    @Test
    void rejectsWeakCredentials() {
        assertThrows(IllegalStateException.class, () -> ProductionSecurityGuard.validateProductionConfiguration(
                "short", ADMIN, ADMIN_EMAIL, DB, ORIGINS));
        assertThrows(IllegalStateException.class, () -> ProductionSecurityGuard.validateProductionConfiguration(
                JWT, "short", ADMIN_EMAIL, DB, ORIGINS));
        assertThrows(IllegalStateException.class, () -> ProductionSecurityGuard.validateProductionConfiguration(
                JWT, ADMIN, ADMIN_EMAIL, "short", ORIGINS));
    }

    @Test
    void rejectsWildcardLocalAndMissingCorsOrigins() {
        for (String origins : new String[]{"*", "http://app.example.com", "http://localhost:5173", "https://127.0.0.1:3000", "https://127.0.0.2", "https://[::1]", "https://10.0.0.1", "https://192.168.1.10", "https://2130706433", "https://internal-service", "https://admin.example.com/path", "https://app.example.com,", "https://app.example.com,,https://admin.example.com", "", null}) {
            assertThrows(IllegalStateException.class, () -> ProductionSecurityGuard.validateProductionConfiguration(
                    JWT, ADMIN, ADMIN_EMAIL, DB, origins));
        }
    }
}
