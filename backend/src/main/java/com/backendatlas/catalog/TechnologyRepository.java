package com.backendatlas.catalog;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;
public interface TechnologyRepository extends JpaRepository<Technology, Long> {
    List<Technology> findAllByActiveTrueOrderByNameAsc();
    List<Technology> findAllByActiveTrueAndLanguage_IdOrderByNameAsc(Long languageId);
    boolean existsByLanguage_IdAndSlugIgnoreCase(Long languageId, String slug);
}
