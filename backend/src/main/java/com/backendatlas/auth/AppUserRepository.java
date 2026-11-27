package com.backendatlas.auth;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Modifying;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;

import java.util.Optional;

public interface AppUserRepository extends JpaRepository<AppUser, Long> {
    Optional<AppUser> findByEmailIgnoreCase(String email);
    boolean existsByEmailIgnoreCase(String email);

    /**
     * Atomically invalidates every access token issued before this update.
     * The version is checked against the database for every authenticated request.
     */
    @Modifying(flushAutomatically = true, clearAutomatically = true)
    @Query("update AppUser user set user.tokenVersion = user.tokenVersion + 1 where user.id = :userId")
    int incrementTokenVersion(@Param("userId") Long userId);
}
