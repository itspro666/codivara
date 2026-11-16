package com.backendatlas.auth;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.CommandLineRunner;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Component;
import java.util.Locale;

@Component
public class AdminBootstrapper implements CommandLineRunner {
    private final AppUserRepository users; private final PasswordEncoder encoder;
    private final String email; private final String password;
    public AdminBootstrapper(AppUserRepository users, PasswordEncoder encoder,
                             @Value("${app.admin.email}") String email,
                             @Value("${app.admin.password}") String password){
        this.users=users;this.encoder=encoder;this.email=email;this.password=password;
    }
    @Override public void run(String... args){
        if(!users.existsByEmailIgnoreCase(email)){
            if(password==null || password.length()<12) throw new IllegalStateException("ADMIN_PASSWORD must be at least 12 characters.");
            users.save(new AppUser("Codivara Admin", email.trim().toLowerCase(Locale.ROOT), encoder.encode(password), "ADMIN"));
        }
    }
}
