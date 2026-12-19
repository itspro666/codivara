package com.backendatlas.auth;

import com.backendatlas.common.ApiDtos.AuthResponse;
import com.backendatlas.common.ApiDtos.LoginRequest;
import com.backendatlas.common.ApiDtos.RegisterRequest;
import com.backendatlas.security.JwtService;
import org.springframework.http.HttpStatus;
import org.springframework.web.server.ResponseStatusException;
import org.junit.jupiter.api.Test;
import org.mockito.ArgumentCaptor;
import org.springframework.security.crypto.password.PasswordEncoder;

import java.util.Locale;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.*;

class AuthServiceTest {
    private final AppUserRepository users = mock(AppUserRepository.class);
    private final PasswordEncoder passwordEncoder = mock(PasswordEncoder.class);
    private final JwtService jwtService = mock(JwtService.class);
    private final AuthService service = new AuthService(users, passwordEncoder, jwtService);

    @Test
    void registrationNormalizesEmailIndependentOfDefaultLocaleAndAcceptsExactBcryptByteLimit() {
        Locale original = Locale.getDefault();
        try {
            Locale.setDefault(Locale.forLanguageTag("tr-TR"));
            String passwordAtByteLimit = "😀".repeat(18);
            when(users.existsByEmailIgnoreCase("info@example.com")).thenReturn(false);
            when(passwordEncoder.encode(passwordAtByteLimit)).thenReturn("encoded-password");

            AppUser persisted = mock(AppUser.class);
            when(persisted.getId()).thenReturn(17L);
            when(persisted.getDisplayName()).thenReturn("Ada");
            when(persisted.getEmail()).thenReturn("info@example.com");
            when(persisted.getRole()).thenReturn("USER");
            when(persisted.getTokenVersion()).thenReturn(0L);
            when(users.saveAndFlush(any(AppUser.class))).thenReturn(persisted);
            when(jwtService.createToken(17L, "info@example.com", "USER", 0L)).thenReturn("test-token");
            when(jwtService.getExpirationSeconds()).thenReturn(900L);

            AuthResponse response = service.register(new RegisterRequest("Ada", "INFO@example.com", passwordAtByteLimit));

            ArgumentCaptor<AppUser> saved = ArgumentCaptor.forClass(AppUser.class);
            verify(users).saveAndFlush(saved.capture());
            assertEquals("info@example.com", saved.getValue().getEmail());
            assertEquals("encoded-password", saved.getValue().getPasswordHash());
            assertEquals("test-token", response.accessToken());
        } finally {
            Locale.setDefault(original);
        }
    }

    @Test
    void duplicateEmailReturnsConflictBeforePasswordHashingOrPersistence() {
        when(users.existsByEmailIgnoreCase("ada@example.com")).thenReturn(true);
        ResponseStatusException exception = assertThrows(ResponseStatusException.class, () ->
                service.register(new RegisterRequest("Ada", "ADA@example.com", "ValidPass123!")));
        assertEquals(HttpStatus.CONFLICT, exception.getStatusCode());
        verify(users, never()).save(any(AppUser.class));
        verifyNoInteractions(passwordEncoder);
    }

    @Test
    void registrationRejectsPasswordWhoseUtf8EncodingWouldExceedBcryptLimit() {
        String oversizedMultibytePassword = "😀".repeat(19);
        assertThrows(IllegalArgumentException.class, () -> service.register(
                new RegisterRequest("Ada", "ada@example.com", oversizedMultibytePassword)));
        verifyNoInteractions(users);
        verifyNoInteractions(passwordEncoder);
    }

    @Test
    void loginRejectsPasswordWhoseUtf8EncodingWouldExceedBcryptLimitBeforeDatabaseLookup() {
        String oversizedMultibytePassword = "😀".repeat(19);
        assertThrows(IllegalArgumentException.class, () -> service.login(
                new LoginRequest("ada@example.com", oversizedMultibytePassword)));
        verifyNoInteractions(users);
        verifyNoInteractions(passwordEncoder);
    }

    @Test
    void loginAcceptsPasswordAtExactBcryptByteLimit() {
        String passwordAtByteLimit = "😀".repeat(18);
        AppUser user = mock(AppUser.class);
        when(users.findByEmailIgnoreCase("ada@example.com")).thenReturn(java.util.Optional.of(user));
        when(user.isEnabled()).thenReturn(true);
        when(user.getPasswordHash()).thenReturn("encoded-password");
        when(passwordEncoder.matches(passwordAtByteLimit, "encoded-password")).thenReturn(true);
        when(user.getId()).thenReturn(17L);
        when(user.getEmail()).thenReturn("ada@example.com");
        when(user.getDisplayName()).thenReturn("Ada");
        when(user.getRole()).thenReturn("USER");
        when(user.getTokenVersion()).thenReturn(0L);
        when(jwtService.createToken(17L, "ada@example.com", "USER", 0L)).thenReturn("test-token");
        when(jwtService.getExpirationSeconds()).thenReturn(900L);

        AuthResponse response = service.login(new LoginRequest("ADA@example.com", passwordAtByteLimit));

        assertEquals("test-token", response.accessToken());
        verify(passwordEncoder).matches(passwordAtByteLimit, "encoded-password");
    }

    @Test
    void logoutAtomicallyInvalidatesAllSessionsForTheAccount() {
        when(users.incrementTokenVersion(17L)).thenReturn(1);
        assertDoesNotThrow(() -> service.logout(17L));
        verify(users).incrementTokenVersion(17L);
    }

    @Test
    void logoutRejectsInvalidOrMissingAccountIds() {
        assertThrows(IllegalStateException.class, () -> service.logout(null));
        assertThrows(IllegalStateException.class, () -> service.logout(0L));
        verify(users, never()).incrementTokenVersion(any());
    }
}
