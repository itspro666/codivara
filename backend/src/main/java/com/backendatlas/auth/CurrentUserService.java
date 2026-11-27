package com.backendatlas.auth;

import org.springframework.security.core.context.SecurityContextHolder;
import org.springframework.security.core.userdetails.UsernameNotFoundException;
import org.springframework.stereotype.Service;

@Service
public class CurrentUserService {
    private final AppUserRepository users;
    public CurrentUserService(AppUserRepository users){this.users=users;}
    public AppUser requireUser(){
        String email = authenticatedEmail();
        return users.findByEmailIgnoreCase(email)
                .orElseThrow(()->new UsernameNotFoundException("User account was not found."));
    }

    /** Must be called inside a transaction; locks the account row to serialize learner writes. */
    public AppUser requireUserForUpdate(){
        String email = authenticatedEmail();
        AppUser user = users.findByEmailIgnoreCase(email)
                .orElseThrow(()->new UsernameNotFoundException("User account was not found."));
        return users.findByIdForUpdate(user.getId())
                .orElseThrow(()->new UsernameNotFoundException("User account was not found."));
    }

    private String authenticatedEmail(){
        var authentication=SecurityContextHolder.getContext().getAuthentication();
        if(authentication==null || authentication.getName()==null) throw new UsernameNotFoundException("Authentication required.");
        return authentication.getName();
    }
}
