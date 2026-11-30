package com.backendatlas.auth;

import com.backendatlas.common.ApiDtos.*;
import com.backendatlas.security.JwtService;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Service;
import org.springframework.http.HttpStatus;
import org.springframework.web.server.ResponseStatusException;
import org.springframework.transaction.annotation.Transactional;

import java.nio.charset.StandardCharsets;
import java.util.Locale;

@Service
public class AuthService {
    private final AppUserRepository users;
    private final PasswordEncoder passwordEncoder;
    private final JwtService jwtService;
    public AuthService(AppUserRepository users, PasswordEncoder passwordEncoder, JwtService jwtService) {
        this.users=users; this.passwordEncoder=passwordEncoder; this.jwtService=jwtService;
    }
    @Transactional
    public AuthResponse register(RegisterRequest request) {
        String email = normalizeEmail(request.email());
        validateBcryptPasswordLength(request.password());
        if (users.existsByEmailIgnoreCase(email)) throw new ResponseStatusException(HttpStatus.CONFLICT, "An account with this email already exists.");
        AppUser user;
        try {
            // Flush here so the database unique constraint resolves concurrent registrations
            // inside this request instead of leaking a late commit-time persistence exception.
            user = users.saveAndFlush(new AppUser(
                    request.displayName().trim(), email, passwordEncoder.encode(request.password()), "USER"));
        } catch (org.springframework.dao.DataIntegrityViolationException ex) {
            // The pre-check is only a friendly fast path; the unique index is authoritative.
            throw new ResponseStatusException(HttpStatus.CONFLICT,
                    "An account with this email already exists.", ex);
        }
        return response(user);
    }
    @Transactional(readOnly=true)
    public AuthResponse login(LoginRequest request) {
        // BCrypt only processes the first 72 UTF-8 bytes. Apply the same bound on login
        // as registration so overlong input cannot be silently truncated by the encoder.
        validateBcryptPasswordLength(request.password());
        AppUser user=users.findByEmailIgnoreCase(normalizeEmail(request.email()))
                 .orElseThrow(() -> new ResponseStatusException(HttpStatus.UNAUTHORIZED, "Email or password is incorrect."));
        if (!user.isEnabled() || !passwordEncoder.matches(request.password(), user.getPasswordHash()))
            throw new ResponseStatusException(HttpStatus.UNAUTHORIZED, "Email or password is incorrect.");
        return response(user);
    }

    /**
     * Revokes all access tokens for the account, including the token used for this request.
     * The database update is atomic and is checked on every subsequent authenticated request.
     */
    @Transactional
    public void logout(Long userId) {
        if (userId == null || userId <= 0 || users.incrementTokenVersion(userId) != 1) {
            throw new IllegalStateException("Unable to invalidate the authenticated account session.");
        }
    }

    public AuthResponse response(AppUser user) {
        return new AuthResponse(jwtService.createToken(user.getId(), user.getEmail(), user.getRole(), user.getTokenVersion()), "Bearer",
                jwtService.getExpirationSeconds(), new UserDto(user.getId(), user.getDisplayName(), user.getEmail(), user.getRole()));
    }

    private String normalizeEmail(String email) {
        if (email == null || email.isBlank()) {
            throw new IllegalArgumentException("A valid email address is required.");
        }
        return email.trim().toLowerCase(Locale.ROOT);
    }

    /** BCrypt only incorporates the first 72 UTF-8 bytes; reject longer passwords consistently. */
    private void validateBcryptPasswordLength(String password) {
        if (password == null || password.getBytes(StandardCharsets.UTF_8).length > 72) {
            throw new IllegalArgumentException("Password must not exceed 72 UTF-8 bytes.");
        }
    }
}
