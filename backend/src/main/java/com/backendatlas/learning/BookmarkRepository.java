package com.backendatlas.learning;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.Modifying;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.jpa.repository.EntityGraph;
import org.springframework.data.repository.query.Param;
import java.util.List;
import java.util.Optional;

public interface BookmarkRepository extends JpaRepository<Bookmark, Long> {
    boolean existsByUser_IdAndQuestion_Id(Long userId, Long questionId);
    Optional<Bookmark> findByUser_IdAndQuestion_Id(Long userId, Long questionId);

    @Modifying
    @Query(value = """
        INSERT IGNORE INTO bookmarks (user_id, question_id)
        VALUES (:userId, :questionId)
        """, nativeQuery = true)
    int insertIfAbsent(@Param("userId") Long userId, @Param("questionId") Long questionId);

    @EntityGraph(attributePaths = {"question.topic.technology.language"})
    @Query("""
        select b from Bookmark b
        join b.question q join q.topic t join t.technology tech join tech.language lang
        where b.user.id = :userId and q.published = true
          and t.active = true and tech.active = true and lang.active = true
        order by b.createdAt desc
        """)
    List<Bookmark> findAllPublicByUserId(@Param("userId") Long userId);

    @EntityGraph(attributePaths = {"question.topic.technology.language"})
    @Query("""
        select b from Bookmark b
        join b.question q join q.topic t join t.technology tech join tech.language lang
        where b.user.id = :userId and q.published = true
          and t.active = true and tech.active = true and lang.active = true
        """)
    Page<Bookmark> findPublicPageByUserId(@Param("userId") Long userId, Pageable pageable);

    @Query("""
        select b.question.id from Bookmark b
        where b.user.id = :userId and b.question.id in :questionIds
        """)
    List<Long> findQuestionIdsByUserIdAndQuestionIds(@Param("userId") Long userId,
                                                      @Param("questionIds") List<Long> questionIds);

    @Query("""
        select count(b.id) from Bookmark b
        join b.question q join q.topic t join t.technology tech join tech.language lang
        where b.user.id = :userId and q.published = true
          and t.active = true and tech.active = true and lang.active = true
        """)
    long countPublicByUserId(@Param("userId") Long userId);
}
