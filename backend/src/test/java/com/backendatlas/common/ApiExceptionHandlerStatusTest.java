package com.backendatlas.common;

import org.junit.jupiter.api.Test;
import org.springframework.http.HttpStatus;
import org.springframework.dao.DataIntegrityViolationException;
import org.springframework.web.server.ResponseStatusException;

import static org.junit.jupiter.api.Assertions.assertEquals;

class ApiExceptionHandlerStatusTest {
    @Test
    void mapsDatabaseUniquenessAndIntegrityConflictsToSafeConflictResponse() {
        ApiExceptionHandler handler = new ApiExceptionHandler();

        var conflict = handler.conflict(new DataIntegrityViolationException("private SQL constraint detail"));

        assertEquals(HttpStatus.CONFLICT, conflict.getStatusCode());
        assertEquals("The request conflicts with an existing record or database constraint.",
                conflict.getBody().get("message"));
        org.junit.jupiter.api.Assertions.assertFalse(
                conflict.getBody().get("message").toString().contains("private SQL"));
    }

    @Test
    void unexpectedExceptionsAreLoggedButReturnOnlyGenericServerMessage() {
        ApiExceptionHandler handler = new ApiExceptionHandler();

        var response = handler.unexpected(new IllegalStateException("private diagnostic detail"));

        assertEquals(HttpStatus.INTERNAL_SERVER_ERROR, response.getStatusCode());
        assertEquals("An unexpected server error occurred.", response.getBody().get("message"));
        org.junit.jupiter.api.Assertions.assertFalse(
                response.getBody().get("message").toString().contains("private diagnostic detail"));
    }

    @Test
    void preservesExplicitHttpStatusForRateLimitAndRunnerErrors() {
        ApiExceptionHandler handler = new ApiExceptionHandler();

        var rateLimited = handler.responseStatus(
            new ResponseStatusException(HttpStatus.TOO_MANY_REQUESTS, "Rate limit reached."));
        var unavailable = handler.responseStatus(
            new ResponseStatusException(HttpStatus.SERVICE_UNAVAILABLE, "Runner unavailable."));

        assertEquals(HttpStatus.TOO_MANY_REQUESTS, rateLimited.getStatusCode());
        assertEquals(HttpStatus.SERVICE_UNAVAILABLE, unavailable.getStatusCode());
    }
}
