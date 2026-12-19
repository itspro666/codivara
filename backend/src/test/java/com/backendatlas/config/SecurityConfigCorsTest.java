package com.backendatlas.config;

import org.junit.jupiter.api.Test;
import org.springframework.http.HttpHeaders;
import org.springframework.mock.web.MockFilterChain;
import org.springframework.mock.web.MockHttpServletRequest;
import org.springframework.mock.web.MockHttpServletResponse;
import org.springframework.web.filter.CorsFilter;

import static org.junit.jupiter.api.Assertions.assertEquals;

class SecurityConfigCorsTest {
    private final SecurityConfig securityConfig = new SecurityConfig();

    @Test
    void isolatedFrontendOriginCanSubmitRegistrationThroughTheProxy() throws Exception {
        CorsFilter filter = new CorsFilter(securityConfig.corsConfigurationSource(
                "http://localhost:23000,http://localhost:3000,http://localhost:5173,http://localhost:4173"));
        MockHttpServletRequest request = request("http://localhost:23000");
        MockHttpServletResponse response = new MockHttpServletResponse();

        filter.doFilter(request, response, new MockFilterChain());

        assertEquals(200, response.getStatus());
        assertEquals("http://localhost:23000", response.getHeader(HttpHeaders.ACCESS_CONTROL_ALLOW_ORIGIN));
    }

    @Test
    void unlistedOriginStillCannotUseTheApiCorsAllowlist() throws Exception {
        CorsFilter filter = new CorsFilter(securityConfig.corsConfigurationSource(
                "http://localhost:23000,http://localhost:3000,http://localhost:5173,http://localhost:4173"));
        MockHttpServletRequest request = request("http://evil.example");
        MockHttpServletResponse response = new MockHttpServletResponse();

        filter.doFilter(request, response, new MockFilterChain());

        assertEquals(403, response.getStatus());
    }

    private MockHttpServletRequest request(String origin) {
        MockHttpServletRequest request = new MockHttpServletRequest();
        request.setMethod("POST");
        request.setRequestURI("/api/auth/register");
        request.addHeader(HttpHeaders.ORIGIN, origin);
        request.addHeader(HttpHeaders.CONTENT_TYPE, "application/json");
        return request;
    }
}
