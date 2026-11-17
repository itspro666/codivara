package com.backendatlas.common;

import org.springframework.http.HttpStatus;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.http.ResponseEntity;
import org.springframework.security.access.AccessDeniedException;
import org.springframework.dao.DataIntegrityViolationException;
import org.springframework.web.bind.MethodArgumentNotValidException;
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
