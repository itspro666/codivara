package com.backendatlas.security;

import tools.jackson.core.type.TypeReference;
import tools.jackson.databind.ObjectMapper;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;

import javax.crypto.Mac;
import javax.crypto.spec.SecretKeySpec;
import java.math.BigDecimal;
import java.math.BigInteger;
import java.nio.charset.StandardCharsets;
import java.time.Instant;
import java.util.Base64;
import java.util.Map;
import java.util.Optional;

/** Issues and validates short-lived HS256 access tokens. Account authorization is resolved from MySQL. */
@Service
public class JwtService {
    private static final Base64.Encoder ENCODER = Base64.getUrlEncoder().withoutPadding();
    private static final Base64.Decoder DECODER = Base64.getUrlDecoder();
    public static final long MAX_ACCESS_TOKEN_SECONDS = 24 * 60 * 60;

    private final byte[] secret;
    private final long expirationSeconds;
    private final ObjectMapper mapper;

    public JwtService(@Value("${app.jwt.secret}") String secret,
                      @Value("${app.jwt.expiration-minutes:720}") long expirationMinutes,
                      ObjectMapper mapper) {
        this.secret = secret.getBytes(StandardCharsets.UTF_8);
        if (this.secret.length < 32) {
            throw new IllegalStateException("JWT secret must contain at least 32 UTF-8 bytes.");
        }
        if (expirationMinutes <= 0) {
            throw new IllegalStateException("JWT expiration must be greater than zero minutes.");
        }
        // Never allow configuration to create an access token lasting more than 24 hours.
        this.expirationSeconds = Math.min(expirationMinutes, MAX_ACCESS_TOKEN_SECONDS / 60) * 60;
        this.mapper = mapper;
    }

    /** Compatibility overload for callers that issue the initial token version. */
    public String createToken(Long userId, String email, String role) {
        return createToken(userId, email, role, 0L);
    }

    public String createToken(Long userId, String email, String role, long tokenVersion) {
        if (userId == null || userId <= 0 || email == null || email.isBlank()
                || role == null || role.isBlank() || tokenVersion < 0) {
            throw new IllegalArgumentException("A positive account ID, email, role and token version are required to issue a token.");
        }
        try {
            String header = ENCODER.encodeToString(mapper.writeValueAsBytes(Map.of("alg", "HS256", "typ", "JWT")));
            long now = Instant.now().getEpochSecond();
            Map<String, Object> claims = Map.of(
                    "sub", email,
                    "uid", userId,
                    // Retained for token compatibility and diagnostics only. The filter never authorizes from it.
                    "role", role,
                    "ver", tokenVersion,
                    "iat", now,
                    "exp", now + expirationSeconds
            );
            String payload = ENCODER.encodeToString(mapper.writeValueAsBytes(claims));
            String unsigned = header + "." + payload;
            return unsigned + "." + ENCODER.encodeToString(sign(unsigned));
        } catch (Exception ex) {
            throw new IllegalStateException("Unable to issue access token", ex);
        }
    }

    public Optional<Map<String, Object>> parseAndValidate(String token) {
        try {
            if (token == null || token.isBlank() || token.length() > 16_384) return Optional.empty();
            String[] parts = token.split("\\.", -1);
            if (parts.length != 3 || parts[0].isBlank() || parts[1].isBlank() || parts[2].isBlank()) return Optional.empty();

            String unsigned = parts[0] + "." + parts[1];
            byte[] received = DECODER.decode(parts[2]);
            if (!java.security.MessageDigest.isEqual(sign(unsigned), received)) return Optional.empty();

            Map<String, Object> header = mapper.readValue(DECODER.decode(parts[0]), new TypeReference<>() {});
            if (!"HS256".equals(header.get("alg")) || !"JWT".equals(header.get("typ"))) return Optional.empty();

            Map<String, Object> claims = mapper.readValue(DECODER.decode(parts[1]), new TypeReference<>() {});
            Object subject = claims.get("sub");
            if (!(subject instanceof String email) || email.isBlank()) return Optional.empty();
            Long userId = exactLong(claims.get("uid"));
            if (userId == null || userId <= 0) return Optional.empty();
            Long tokenVersion = exactLong(claims.get("ver"));
            if (tokenVersion == null || tokenVersion < 0) return Optional.empty();

            Long issuedAt = exactLong(claims.get("iat"));
            Long expiresAt = exactLong(claims.get("exp"));
            if (issuedAt == null || expiresAt == null) return Optional.empty();

            long now = Instant.now().getEpochSecond();
            if (issuedAt > now || expiresAt <= now || expiresAt <= issuedAt) return Optional.empty();
            long lifetime = Math.subtractExact(expiresAt, issuedAt);
            if (lifetime > MAX_ACCESS_TOKEN_SECONDS) return Optional.empty();

            // Validate nbf when supplied; tokens without it remain compatible.
            if (claims.containsKey("nbf")) {
                Long notBefore = exactLong(claims.get("nbf"));
                if (notBefore == null || notBefore > now || notBefore >= expiresAt) return Optional.empty();
            }

            // The role claim is deliberately not used to grant authority.
            if (!(claims.get("role") instanceof String role) || role.isBlank()) return Optional.empty();
            return Optional.of(claims);
        } catch (Exception ex) {
            return Optional.empty();
        }
    }

    public long getExpirationSeconds() { return expirationSeconds; }

    private Long exactLong(Object value) {
        try {
            if (value instanceof BigInteger integer) return integer.longValueExact();
            if (value instanceof BigDecimal decimal) return decimal.longValueExact();
            if (value instanceof Number number) {
                double asDouble = number.doubleValue();
                long asLong = number.longValue();
                if (!Double.isFinite(asDouble) || asDouble != (double) asLong) return null;
                return asLong;
            }
            return null;
        } catch (ArithmeticException ex) {
            return null;
        }
    }

    private byte[] sign(String value) throws Exception {
        Mac mac = Mac.getInstance("HmacSHA256");
        mac.init(new SecretKeySpec(secret, "HmacSHA256"));
        return mac.doFinal(value.getBytes(StandardCharsets.US_ASCII));
    }
}
