package com.backendatlas.playground;

import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Pattern;
import jakarta.validation.constraints.Size;

/** Request/response contracts for the standalone, non-persisting code playground. */
public final class CodePlaygroundDtos {
    private CodePlaygroundDtos() {}

    public record RunRequest(
        @NotBlank(message = "Choose a supported language.")
        @Pattern(regexp = "python|java|cpp|javascript", message = "Unsupported language.")
        String language,
        @NotBlank(message = "Source code cannot be empty.")
        @Size(max = 32_768, message = "Source code is too large.")
        String sourceCode,
        @Size(max = 16_384, message = "Standard input is too large.")
        String stdin
    ) {}
}
