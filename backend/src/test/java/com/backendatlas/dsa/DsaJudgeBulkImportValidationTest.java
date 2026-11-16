package com.backendatlas.dsa;

import com.backendatlas.dsa.DsaJudgeDtos.BulkTestCaseRequest;
import com.backendatlas.dsa.DsaJudgeDtos.TestCaseRequest;
import jakarta.validation.Validation;
import jakarta.validation.Validator;
import org.junit.jupiter.api.Test;

import java.util.List;

import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertTrue;

class DsaJudgeBulkImportValidationTest {
    private final Validator validator = Validation.buildDefaultValidatorFactory().getValidator();

    @Test
    void acceptsBoundedNonEmptyDraftBatch() {
        BulkTestCaseRequest request = new BulkTestCaseRequest(List.of(
            new TestCaseRequest("visible sample", "1\n", "1\n", false, 0),
            new TestCaseRequest("hidden edge", "0\n", "0\n", true, 10)
        ));

        assertTrue(validator.validate(request).isEmpty());
    }

    @Test
    void rejectsEmptyBatch() {
        assertFalse(validator.validate(new BulkTestCaseRequest(List.of())).isEmpty());
    }

    @Test
    void rejectsMoreThanFiftyCases() {
        List<TestCaseRequest> cases = java.util.stream.IntStream.range(0, 51)
            .mapToObj(i -> new TestCaseRequest("case " + i, "in", "out", false, i))
            .toList();

        assertFalse(validator.validate(new BulkTestCaseRequest(cases)).isEmpty());
    }

    @Test
    void cascadesValidationToEveryImportedCase() {
        BulkTestCaseRequest request = new BulkTestCaseRequest(List.of(
            new TestCaseRequest(" ", "in", "out", false, 0)
        ));

        assertFalse(validator.validate(request).isEmpty());
    }
}
