package com.backendatlas.security;

import org.junit.jupiter.api.Test;
import tools.jackson.databind.json.JsonMapper;

import java.time.Instant;
import java.util.Map;

import static org.junit.jupiter.api.Assertions.*;

class JwtServiceTest {
    private static final String SECRET = "unit-test-secret-with-at-least-32-bytes-long";
    private final JsonMapper mapper = JsonMapper.builder().build();

    @Test
    void createsAndValidatesSignedTokenIncludingSessionVersion() {
        JwtService service = new JwtService(SECRET, 15, mapper);
        String token = service.createToken(42L, "dev@example.com", "USER", 7L);
        var claims = service.parseAndValidate(token);
        assertTrue(claims.isPresent());
        assertEquals("dev@example.com", claims.get().get("sub"));
        assertEquals("USER", claims.get().get("role"));
        assertEquals(42, ((Number) claims.get().get("uid")).longValue());
        assertEquals(7, ((Number) claims.get().get("ver")).longValue());
        assertEquals(900, service.getExpirationSeconds());
    }

    @Test
    void capsConfiguredLifetimeAtTwentyFourHours() {
        JwtService service = new JwtService(SECRET, 10_000, mapper);
        assertEquals(JwtService.MAX_ACCESS_TOKEN_SECONDS, service.getExpirationSeconds());
    }

    @Test
    void rejectsTamperedToken() {
        JwtService service = new JwtService(SECRET, 15, mapper);
        String token = service.createToken(42L, "dev@example.com", "USER");
        String[] parts = token.split("\\.");
        parts[1] = (parts[1].startsWith("A") ? "B" : "A") + parts[1].substring(1);
        assertTrue(service.parseAndValidate(String.join(".", parts)).isEmpty());
    }

    @Test
    void rejectsTokenIssuedInTheFuture() {
        JwtService service = new JwtService(SECRET, 15, mapper);
        long future = Instant.now().getEpochSecond() + 120;
        assertTrue(service.parseAndValidate(signedToken(Map.of(
                "sub", "dev@example.com", "uid", 42, "role", "USER", "ver", 0, "iat", future, "exp", future + 300
        ))).isEmpty());
    }

    @Test
    void rejectsTokenWithMoreThanTwentyFourHoursOfLifetime() {
        JwtService service = new JwtService(SECRET, 15, mapper);
        long now = Instant.now().getEpochSecond();
        assertTrue(service.parseAndValidate(signedToken(Map.of(
                "sub", "dev@example.com", "uid", 42, "role", "USER", "ver", 0, "iat", now, "exp", now + 86_401
        ))).isEmpty());
    }

    @Test
    void rejectsExpiredToken() {
        JwtService service = new JwtService(SECRET, 15, mapper);
        long now = Instant.now().getEpochSecond();
        assertTrue(service.parseAndValidate(signedToken(Map.of(
                "sub", "dev@example.com", "uid", 42, "role", "USER", "ver", 0, "iat", now - 600, "exp", now - 1
        ))).isEmpty());
    }

    @Test
    void rejectsMissingIssueTimeAndInvalidIdentityOrSessionClaims() {
        JwtService service = new JwtService(SECRET, 15, mapper);
        long now = Instant.now().getEpochSecond();
        assertTrue(service.parseAndValidate(signedToken(Map.of(
                "sub", "dev@example.com", "uid", 42, "role", "USER", "ver", 0, "exp", now + 300
        ))).isEmpty());
        assertTrue(service.parseAndValidate(signedToken(Map.of(
                "sub", "dev@example.com", "uid", 0, "role", "USER", "ver", 0, "iat", now, "exp", now + 300
        ))).isEmpty());
        assertTrue(service.parseAndValidate(signedToken(Map.of(
                "sub", "dev@example.com", "uid", 42, "role", "USER", "ver", -1, "iat", now, "exp", now + 300
        ))).isEmpty());
        assertTrue(service.parseAndValidate(signedToken(Map.of(
                "sub", "dev@example.com", "uid", 42, "role", "USER", "iat", now, "exp", now + 300
        ))).isEmpty());
    }

    @Test
    void refusesShortSigningSecretAndInvalidExpiration() {
        assertThrows(IllegalStateException.class, () -> new JwtService("too-short", 15, mapper));
        assertThrows(IllegalStateException.class, () -> new JwtService(SECRET, 0, mapper));
    }

    private String signedToken(Map<String, Object> claims) {
        try {
            var encoder = java.util.Base64.getUrlEncoder().withoutPadding();
            String header = encoder.encodeToString(mapper.writeValueAsBytes(Map.of("alg", "HS256", "typ", "JWT")));
            String payload = encoder.encodeToString(mapper.writeValueAsBytes(claims));
            String unsigned = header + "." + payload;
            javax.crypto.Mac mac = javax.crypto.Mac.getInstance("HmacSHA256");
            mac.init(new javax.crypto.spec.SecretKeySpec(SECRET.getBytes(java.nio.charset.StandardCharsets.UTF_8), "HmacSHA256"));
            byte[] signature = mac.doFinal(unsigned.getBytes(java.nio.charset.StandardCharsets.US_ASCII));
            return unsigned + "." + encoder.encodeToString(signature);
        } catch (Exception ex) {
            throw new AssertionError("Could not create a JWT test fixture", ex);
        }
    }
}
