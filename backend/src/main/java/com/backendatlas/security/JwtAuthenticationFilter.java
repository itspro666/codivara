package com.backendatlas.security;

import com.backendatlas.auth.AppUser;
import com.backendatlas.auth.AppUserRepository;
import jakarta.servlet.FilterChain;
import jakarta.servlet.ServletException;
import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;
import org.springframework.security.authentication.UsernamePasswordAuthenticationToken;
import org.springframework.security.core.authority.SimpleGrantedAuthority;
import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.stereotype.Component;
import org.springframework.web.filter.OncePerRequestFilter;

import java.io.IOException;
import java.util.List;
import java.util.Locale;
import java.util.Map;

/** Validates the token, then resolves account identity, enabled state and role from MySQL on every request. */
@Component
public class JwtAuthenticationFilter extends OncePerRequestFilter {
    private final JwtService jwtService;
    private final AppUserRepository users;

    public JwtAuthenticationFilter(JwtService jwtService, AppUserRepository users) {
        this.jwtService = jwtService;
        this.users = users;
    }

    @Override
    protected void doFilterInternal(HttpServletRequest request, HttpServletResponse response, FilterChain chain)
            throws ServletException, IOException {
        String header = request.getHeader("Authorization");
        if (header != null && header.startsWith("Bearer ")
                && SecurityContextHolder.getContext().getAuthentication() == null) {
            jwtService.parseAndValidate(header.substring(7).trim()).ifPresent(claims -> authenticateFromDatabase(claims));
        }
        chain.doFilter(request, response);
    }

    private void authenticateFromDatabase(Map<String, Object> claims) {
        Object subjectClaim = claims.get("sub");
        Object idClaim = claims.get("uid");
        if (!(subjectClaim instanceof String tokenEmail) || !(idClaim instanceof Number tokenId)) return;

        long accountId = tokenId.longValue();
        if (accountId <= 0) return;

        users.findById(accountId).filter(AppUser::isEnabled).filter(account ->
                account.getId() != null && account.getId().equals(accountId)
                        && account.getEmail() != null && account.getEmail().equalsIgnoreCase(tokenEmail)
        ).ifPresent(account -> grantDatabaseRole(account));
    }

    private void grantDatabaseRole(AppUser account) {
        String role = account.getRole() == null ? "" : account.getRole().trim().toUpperCase(Locale.ROOT);
        if (!List.of("USER", "ADMIN").contains(role)) return;
        var authentication = new UsernamePasswordAuthenticationToken(
                account.getEmail(), null, List.of(new SimpleGrantedAuthority("ROLE_" + role)));
        SecurityContextHolder.getContext().setAuthentication(authentication);
    }
}
