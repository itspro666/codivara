package com.backendatlas.auth;

import com.backendatlas.common.ApiDtos.*;
import jakarta.validation.Valid;
import org.springframework.web.bind.annotation.*;

@RestController @RequestMapping("/api/auth")
public class AuthController {
    private final AuthService authService; private final CurrentUserService currentUserService;
    public AuthController(AuthService authService, CurrentUserService currentUserService){this.authService=authService;this.currentUserService=currentUserService;}
    @PostMapping("/register") public AuthResponse register(@Valid @RequestBody RegisterRequest request){return authService.register(request);}
    @PostMapping("/login") public AuthResponse login(@Valid @RequestBody LoginRequest request){return authService.login(request);}
    @GetMapping("/me") public UserDto me(){var u=currentUserService.requireUser();return new UserDto(u.getId(),u.getDisplayName(),u.getEmail(),u.getRole());}
}
