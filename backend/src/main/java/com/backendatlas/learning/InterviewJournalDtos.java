package com.backendatlas.learning;

import jakarta.validation.constraints.*;
import java.time.LocalDateTime;
import java.util.List;

public final class InterviewJournalDtos {
    private InterviewJournalDtos() {}
    public record SessionRequest(
        @NotBlank @Size(max=120) String roleTitle,
        @Size(max=120) String companyName,
        @NotNull LocalDateTime scheduledAt,
        @NotBlank @Pattern(regexp="TECHNICAL|DSA|HR|SYSTEM_DESIGN|MIXED") String interviewType,
        @NotBlank @Pattern(regexp="PLANNED|COMPLETED|CANCELLED") String status,
        @Min(1) @Max(5) Integer confidenceRating,
        @Size(max=80) String outcome,
        @Size(max=1200) String topicsCovered,
        @Size(max=4000) String preparationNotes,
        @Size(max=4000) String reflectionNotes
    ) {}
    public record SessionDto(Long id,String roleTitle,String companyName,LocalDateTime scheduledAt,String interviewType,
        String status,Integer confidenceRating,String outcome,String topicsCovered,String preparationNotes,
        String reflectionNotes,LocalDateTime createdAt,LocalDateTime updatedAt) {}
    public record Summary(int totalSessions,int plannedSessions,int completedSessions,int cancelledSessions,
        Double averageConfidence,LocalDateTime nextInterview,List<SessionDto> recentSessions) {}
}
