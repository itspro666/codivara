package com.backendatlas.learning;

import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;
import java.util.Optional;

public interface BookmarkRepository extends JpaRepository<Bookmark, Long> {
    boolean existsByUser_IdAndQuestion_Id(Long userId, Long questionId);
    Optional<Bookmark> findByUser_IdAndQuestion_Id(Long userId, Long questionId);
    List<Bookmark> findAllByUser_IdAndQuestion_PublishedTrueOrderByCreatedAtDesc(Long userId);
}
