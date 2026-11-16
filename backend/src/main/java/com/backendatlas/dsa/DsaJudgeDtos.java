package com.backendatlas.dsa;

import jakarta.validation.constraints.Max;
import jakarta.validation.constraints.Min;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotEmpty;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Pattern;
import jakarta.validation.constraints.Size;

import java.util.List;

public final class DsaJudgeDtos {
    private DsaJudgeDtos() {}

    public record SubmitRequest(
        @NotBlank @Pattern(regexp = "python|java|cpp|javascript") String language,
        @NotBlank @Size(max = 32768) String sourceCode
    ) {}

    public record ConfigRequest(
        @NotBlank @Size(min = 8, max = 3000) String inputContract,
        @NotBlank @Size(min = 8, max = 3000) String outputContract,
        @NotEmpty List<@Pattern(regexp = "python|java|cpp|javascript") String> supportedLanguages,
        @Min(250) @Max(5000) int timeLimitMs,
        @Min(32) @Max(256) int memoryLimitMb
    ) {}

    public record TestCaseRequest(
        @NotBlank @Size(min = 2, max = 180) String title,
        @NotNull @Size(max = 16384) String stdin,
        @NotNull @Size(max = 16384) String expectedStdout,
        boolean hidden,
        @Min(0) @Max(1000) int sortOrder
    ) {}

    public record BulkTestCaseRequest(
        @NotEmpty @Size(max = 50) List<@jakarta.validation.Valid TestCaseRequest> testCases
    ) {}

    public record TestCaseReviewRequest(
        @NotBlank @Pattern(regexp = "APPROVE|REJECT") String decision,
        @NotBlank @Size(min = 12, max = 2000) String reviewNotes
    ) {}

    public record ConfigReviewRequest(
        @NotBlank @Pattern(regexp = "READY|PAUSED|DRAFT") String decision,
        @NotBlank @Size(min = 12, max = 2000) String reviewNotes
    ) {}
}
