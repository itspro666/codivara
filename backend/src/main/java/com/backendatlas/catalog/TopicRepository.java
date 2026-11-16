package com.backendatlas.catalog;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.List;
public interface TopicRepository extends JpaRepository<Topic, Long> {
    List<Topic> findAllByTechnology_IdOrderBySortOrderAsc(Long technologyId);
    List<Topic> findAllByActiveTrueOrderByTitleAsc();
    List<Topic> findAllByActiveTrueAndTechnology_IdOrderBySortOrderAsc(Long technologyId);
    boolean existsByTechnology_IdAndSlugIgnoreCase(Long technologyId, String slug);
}
