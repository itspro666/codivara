package com.backendatlas.catalog;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;
import java.util.Optional;
public interface LanguageRepository extends JpaRepository<Language, Long> {
    List<Language> findAllByActiveTrueOrderByNameAsc();
    Optional<Language> findBySlugIgnoreCase(String slug);
    boolean existsByNameIgnoreCase(String name);
}
