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
        AppUser account = account(42L, "dev@example.com", "ADMIN", true);
        when(users.findById(42L)).thenReturn(Optional.of(account));
        // Token says USER, while the current DB record says ADMIN.
        invoke(jwt.createToken(42L, "dev@example.com", "USER"));
        assertNotNull(SecurityContextHolder.getContext().getAuthentication());
        assertTrue(SecurityContextHolder.getContext().getAuthentication().getAuthorities()
                .stream().anyMatch(a -> a.getAuthority().equals("ROLE_ADMIN")));
    }

    @Test
    void roleDowngradeTakesEffectOnTheVeryNextRequest() throws Exception {
        AppUser account = account(42L, "dev@example.com", "USER", true);
        when(users.findById(42L)).thenReturn(Optional.of(account));
        // Even if the already-issued token claims ADMIN, the current DB role is USER.
        invoke(jwt.createToken(42L, "dev@example.com", "ADMIN"));
        assertTrue(SecurityContextHolder.getContext().getAuthentication().getAuthorities()
                .stream().anyMatch(a -> a.getAuthority().equals("ROLE_USER")));
        assertFalse(SecurityContextHolder.getContext().getAuthentication().getAuthorities()
                .stream().anyMatch(a -> a.getAuthority().equals("ROLE_ADMIN")));
    }

    @Test
    void disabledAccountCannotUseAnAlreadyIssuedToken() throws Exception {
        AppUser disabled = account(42L, "dev@example.com", "ADMIN", false);
        when(users.findById(42L)).thenReturn(Optional.of(disabled));
        invoke(jwt.createToken(42L, "dev@example.com", "ADMIN"));
        assertNull(SecurityContextHolder.getContext().getAuthentication());
    }

    @Test
    void mismatchedTokenEmailCannotAuthenticateAnotherAccountId() throws Exception {
        AppUser mismatchedEmail = account(42L, "other@example.com", "ADMIN", true);
        when(users.findById(42L)).thenReturn(Optional.of(mismatchedEmail));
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
        AppUser mismatchedId = account(43L, "dev@example.com", "ADMIN", true);
        when(users.findById(42L)).thenReturn(Optional.of(mismatchedId));
        invoke(jwt.createToken(42L, "dev@example.com", "ADMIN"));
        assertNull(SecurityContextHolder.getContext().getAuthentication());
    }

    @Test
    void unknownDatabaseRoleFailsClosed() throws Exception {
        AppUser unknownRole = account(42L, "dev@example.com", "SUPERUSER", true);
        when(users.findById(42L)).thenReturn(Optional.of(unknownRole));
        invoke(jwt.createToken(42L, "dev@example.com", "ADMIN"));
        assertNull(SecurityContextHolder.getContext().getAuthentication());
    }

    private AppUser account(Long id, String email, String role, boolean enabled) {
        AppUser account = mock(AppUser.class);
        when(account.getId()).thenReturn(id);
        when(account.getEmail()).thenReturn(email);
        when(account.getRole()).thenReturn(role);
        when(account.isEnabled()).thenReturn(enabled);
        return account;
    }

    private void invoke(String token) throws Exception {
        MockHttpServletRequest request = new MockHttpServletRequest();
        request.addHeader("Authorization", "Bearer " + token);
        MockHttpServletResponse response = new MockHttpServletResponse();
        filter.doFilter(request, response, new MockFilterChain());
    }
}
