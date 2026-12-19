package com.backendatlas.auth;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.CommandLineRunner;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Component;

import java.util.Locale;

@Component
public class AdminBootstrapper implements CommandLineRunner {
    private static final int MIN_ADMIN_PASSWORD_LENGTH = 12;

    private final AppUserRepository users;
    private final PasswordEncoder encoder;
    private final String email;
    private final String password;

    public AdminBootstrapper(AppUserRepository users, PasswordEncoder encoder,
                             @Value("${app.admin.email}") String email,
                             @Value("${app.admin.password}") String password) {
        this.users = users;
        this.encoder = encoder;
        this.email = email;
        this.password = password;
    }

    @Override
    public void run(String... args) {
        if (email == null || email.isBlank()) {
            throw new IllegalStateException("ADMIN_EMAIL must be configured.");
        }
        String normalizedEmail = email.trim().toLowerCase(Locale.ROOT);

        var existing = users.findByEmailIgnoreCase(normalizedEmail);
        if (existing.isPresent()) {
            AppUser account = existing.get();
            // Never silently promote an ordinary account because an environment variable
            // happens to point at its email address.
            if (!"ADMIN".equalsIgnoreCase(account.getRole()) || !account.isEnabled()) {
                throw new IllegalStateException(
                        "The configured admin account already exists but is not an enabled ADMIN account. Resolve it through an explicit admin-provisioning procedure.");
            }
            return;
        }

        if (password == null || password.length() < MIN_ADMIN_PASSWORD_LENGTH) {
            throw new IllegalStateException(
                    "ADMIN_PASSWORD must be at least " + MIN_ADMIN_PASSWORD_LENGTH + " characters.");
        }

        users.save(new AppUser(
                "Codivara Admin",
                normalizedEmail,
                encoder.encode(password),
                "ADMIN"));
    }
}
