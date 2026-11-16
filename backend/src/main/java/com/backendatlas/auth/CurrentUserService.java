package com.backendatlas.auth;

import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.security.core.userdetails.UsernameNotFoundException;
import org.springframework.stereotype.Service;

@Service
public class CurrentUserService {
    private final AppUserRepository users;
    public CurrentUserService(AppUserRepository users){this.users=users;}
    public AppUser requireUser(){
        var authentication=SecurityContextHolder.getContext().getAuthentication();
        if(authentication==null || authentication.getName()==null) throw new UsernameNotFoundException("Authentication required.");
        return users.findByEmailIgnoreCase(authentication.getName())
                .orElseThrow(()->new UsernameNotFoundException("User account was not found."));
    }
}
