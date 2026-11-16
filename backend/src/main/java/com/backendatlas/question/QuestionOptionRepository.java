package com.backendatlas.question;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.Optional;
public interface QuestionOptionRepository extends JpaRepository<QuestionOption, Long> {
    Optional<QuestionOption> findByIdAndQuestion_Id(Long id, Long questionId);
}
