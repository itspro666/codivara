package com.backendatlas.common;

import org.springframework.http.HttpStatus;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.http.ResponseEntity;
import org.springframework.security.access.AccessDeniedException;
import org.springframework.dao.DataIntegrityViolationException;
import org.springframework.web.bind.MethodArgumentNotValidException;
import org.springframework.web.HttpRequestMethodNotSupportedException;
import org.springframework.web.HttpMediaTypeNotSupportedException;
import org.springframework.web.servlet.resource.NoResourceFoundException;
import org.springframework.web.method.annotation.MethodArgumentTypeMismatchException;
import org.springframework.http.converter.HttpMessageNotReadableException;
import org.springframework.security.core.userdetails.UsernameNotFoundException;
import jakarta.persistence.EntityNotFoundException;
import jakarta.validation.ConstraintViolationException;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;
import org.springframework.web.server.ResponseStatusException;
import java.util.LinkedHashMap;
import java.util.Map;

@RestControllerAdvice
public class ApiExceptionHandler {
    private static final Logger LOG = LoggerFactory.getLogger(ApiExceptionHandler.class);
    @ExceptionHandler(MethodArgumentNotValidException.class)
    ResponseEntity<Map<String,Object>> validation(MethodArgumentNotValidException ex){
        String message=ex.getBindingResult().getFieldErrors().stream().findFirst().map(e->e.getField()+": "+e.getDefaultMessage()).orElse("Request validation failed.");
        return response(HttpStatus.BAD_REQUEST,message);
    }
    @ExceptionHandler({HttpMessageNotReadableException.class, MethodArgumentTypeMismatchException.class,
            ConstraintViolationException.class})
    ResponseEntity<Map<String,Object>> malformedRequest(Exception ex) {
        return response(HttpStatus.BAD_REQUEST, "The request contains invalid or malformed values.");
    }

    @ExceptionHandler(EntityNotFoundException.class)
    ResponseEntity<Map<String,Object>> notFound(EntityNotFoundException ex) {
        return response(HttpStatus.NOT_FOUND, ex.getMessage() == null ? "The requested resource was not found." : ex.getMessage());
    }

    @ExceptionHandler(NoResourceFoundException.class)
    ResponseEntity<Map<String,Object>> routeNotFound(NoResourceFoundException ex) {
        return response(HttpStatus.NOT_FOUND, "The requested API resource was not found.");
    }

    @ExceptionHandler(HttpRequestMethodNotSupportedException.class)
    ResponseEntity<Map<String,Object>> methodNotAllowed(HttpRequestMethodNotSupportedException ex) {
        return response(HttpStatus.METHOD_NOT_ALLOWED, "The HTTP method is not supported for this resource.");
    }

    @ExceptionHandler(HttpMediaTypeNotSupportedException.class)
    ResponseEntity<Map<String,Object>> unsupportedMediaType(HttpMediaTypeNotSupportedException ex) {
        return response(HttpStatus.UNSUPPORTED_MEDIA_TYPE, "The request content type is not supported.");
    }

    @ExceptionHandler(UsernameNotFoundException.class)
    ResponseEntity<Map<String,Object>> unauthenticated(UsernameNotFoundException ex) {
        return response(HttpStatus.UNAUTHORIZED, "Authentication is required for this account.");
    }

    @ExceptionHandler(IllegalArgumentException.class)
    ResponseEntity<Map<String,Object>> badRequest(IllegalArgumentException ex){return response(HttpStatus.BAD_REQUEST,ex.getMessage());}
    @ExceptionHandler(DataIntegrityViolationException.class)
    ResponseEntity<Map<String,Object>> conflict(DataIntegrityViolationException ex){
        // Do not expose SQL, constraint names, or submitted values to the caller.
        return response(HttpStatus.CONFLICT,"The request conflicts with an existing record or database constraint.");
    }
    @ExceptionHandler(AccessDeniedException.class)
    ResponseEntity<Map<String,Object>> forbidden(AccessDeniedException ex){return response(HttpStatus.FORBIDDEN,"You do not have permission to perform this action.");}
    @ExceptionHandler(ResponseStatusException.class)
    ResponseEntity<Map<String,Object>> responseStatus(ResponseStatusException ex){
        HttpStatus status = HttpStatus.resolve(ex.getStatusCode().value());
        return response(status == null ? HttpStatus.INTERNAL_SERVER_ERROR : status,
            ex.getReason() == null || ex.getReason().isBlank() ? "The request could not be completed." : ex.getReason());
    }
    @ExceptionHandler(Exception.class)
    ResponseEntity<Map<String,Object>> unexpected(Exception ex){
        // Keep diagnostics in server logs while returning no exception or SQL details to clients.
        LOG.error("Unhandled API exception type={}", ex.getClass().getName(), ex);
        return response(HttpStatus.INTERNAL_SERVER_ERROR,"An unexpected server error occurred.");
    }
    private ResponseEntity<Map<String,Object>> response(HttpStatus status,String message){
        Map<String,Object> body=new LinkedHashMap<>();body.put("status",status.value());body.put("error",status.getReasonPhrase());body.put("message",message);
        return ResponseEntity.status(status).body(body);
    }
}
