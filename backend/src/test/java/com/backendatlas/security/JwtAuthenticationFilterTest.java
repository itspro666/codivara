package com.backendatlas.security;

import com.backendatlas.auth.AppUser;
import com.backendatlas.auth.AppUserRepository;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.mock.web.MockHttpServletRequest;
import org.springframework.mock.web.MockHttpServletResponse;
import org.springframework.mock.web.MockFilterChain;
import org.springframework.security.core.context.SecurityContextHolder;
import tools.jackson.databind.json.JsonMapper;

import java.util.Optional;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.Mockito.*;

class JwtAuthenticationFilterTest {
    private static final String SECRET = "unit-test-secret-with-at-least-32-bytes-long";
    private final AppUserRepository users = mock(AppUserRepository.class);
    private final JwtService jwt = new JwtService(SECRET, 15, JsonMapper.builder().build());
    private final JwtAuthenticationFilter filter = new JwtAuthenticationFilter(jwt, users);

    @BeforeEach
    void clearBefore() {
        SecurityContextHolder.clearContext();
        reset(users);
    }

    @AfterEach
    void clearAfter() {
        SecurityContextHolder.clearContext();
    }

    @Test
    void usesCurrentDatabaseRoleInsteadOfRoleClaimInToken() throws Exception {
        AppUser account = account(42L, "dev@example.com", "ADMIN", true, 0L);
        when(users.findById(42L)).thenReturn(Optional.of(account));
        invoke(jwt.createToken(42L, "dev@example.com", "USER"));
        assertNotNull(SecurityContextHolder.getContext().getAuthentication());
        assertTrue(SecurityContextHolder.getContext().getAuthentication().getAuthorities()
                .stream().anyMatch(a -> a.getAuthority().equals("ROLE_ADMIN")));
    }

    @Test
    void roleDowngradeTakesEffectOnTheVeryNextRequest() throws Exception {
        AppUser account = account(42L, "dev@example.com", "USER", true, 0L);
        when(users.findById(42L)).thenReturn(Optional.of(account));
        invoke(jwt.createToken(42L, "dev@example.com", "ADMIN"));
        assertTrue(SecurityContextHolder.getContext().getAuthentication().getAuthorities()
                .stream().anyMatch(a -> a.getAuthority().equals("ROLE_USER")));
        assertFalse(SecurityContextHolder.getContext().getAuthentication().getAuthorities()
                .stream().anyMatch(a -> a.getAuthority().equals("ROLE_ADMIN")));
    }

    @Test
    void disabledAccountCannotUseAnAlreadyIssuedToken() throws Exception {
        AppUser account = account(42L, "dev@example.com", "ADMIN", false, 0L);
        when(users.findById(42L)).thenReturn(Optional.of(account));
        invoke(jwt.createToken(42L, "dev@example.com", "ADMIN"));
        assertNull(SecurityContextHolder.getContext().getAuthentication());
    }

    @Test
    void mismatchedTokenEmailCannotAuthenticateAnotherAccountId() throws Exception {
        AppUser account = account(42L, "other@example.com", "ADMIN", true, 0L);
        when(users.findById(42L)).thenReturn(Optional.of(account));
        invoke(jwt.createToken(42L, "dev@example.com", "ADMIN"));
        assertNull(SecurityContextHolder.getContext().getAuthentication());
    }

    @Test
    void missingAccountCannotAuthenticate() throws Exception {
        when(users.findById(42L)).thenReturn(Optional.empty());
        invoke(jwt.createToken(42L, "dev@example.com", "ADMIN"));
        assertNull(SecurityContextHolder.getContext().getAuthentication());
    }

    @Test
    void accountIdReturnedByRepositoryMustMatchTokenIdentity() throws Exception {
        AppUser account = account(43L, "dev@example.com", "ADMIN", true, 0L);
        when(users.findById(42L)).thenReturn(Optional.of(account));
        invoke(jwt.createToken(42L, "dev@example.com", "ADMIN"));
        assertNull(SecurityContextHolder.getContext().getAuthentication());
    }

    @Test
    void tokenIssuedBeforeAccountSessionRevocationCannotAuthenticate() throws Exception {
        AppUser account = account(42L, "dev@example.com", "USER", true, 1L);
        when(users.findById(42L)).thenReturn(Optional.of(account));
        invoke(jwt.createToken(42L, "dev@example.com", "USER", 0L));
        assertNull(SecurityContextHolder.getContext().getAuthentication());
    }

    @Test
    void unknownDatabaseRoleFailsClosed() throws Exception {
        AppUser account = account(42L, "dev@example.com", "SUPERUSER", true, 0L);
        when(users.findById(42L)).thenReturn(Optional.of(account));
        invoke(jwt.createToken(42L, "dev@example.com", "ADMIN"));
        assertNull(SecurityContextHolder.getContext().getAuthentication());
    }

    private AppUser account(Long id, String email, String role, boolean enabled, long tokenVersion) {
        AppUser account = mock(AppUser.class);
        when(account.getId()).thenReturn(id);
        when(account.getEmail()).thenReturn(email);
        when(account.getRole()).thenReturn(role);
        when(account.isEnabled()).thenReturn(enabled);
        when(account.getTokenVersion()).thenReturn(tokenVersion);
        return account;
    }

    private void invoke(String token) throws Exception {
        MockHttpServletRequest request = new MockHttpServletRequest();
        request.addHeader("Authorization", "Bearer " + token);
        MockHttpServletResponse response = new MockHttpServletResponse();
        filter.doFilter(request, response, new MockFilterChain());
    }
}
