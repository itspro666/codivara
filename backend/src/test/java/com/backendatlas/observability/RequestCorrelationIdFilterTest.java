package com.backendatlas.observability;

import jakarta.servlet.ServletException;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.Test;
import org.slf4j.MDC;
import org.springframework.mock.web.MockHttpServletRequest;
import org.springframework.mock.web.MockHttpServletResponse;

import java.io.IOException;
import java.util.UUID;
import java.util.concurrent.atomic.AtomicReference;

import static org.junit.jupiter.api.Assertions.*;

class RequestCorrelationIdFilterTest {
    private final RequestCorrelationIdFilter filter = new RequestCorrelationIdFilter();

    @AfterEach
    void clearMdc() {
        MDC.clear();
    }

    @Test
    void generatesResponseIdAndExposesSameIdInMdcDuringRequest() throws ServletException, IOException {
        MockHttpServletRequest request = new MockHttpServletRequest();
        MockHttpServletResponse response = new MockHttpServletResponse();
        AtomicReference<String> observedId = new AtomicReference<>();

        filter.doFilter(request, response, (servletRequest, servletResponse) ->
                observedId.set(MDC.get(RequestCorrelationIdFilter.MDC_KEY)));

        String responseId = response.getHeader(RequestCorrelationIdFilter.HEADER_NAME);
        assertNotNull(responseId);
        assertEquals(responseId, observedId.get());
        assertDoesNotThrow(() -> UUID.fromString(responseId));
        assertNull(MDC.get(RequestCorrelationIdFilter.MDC_KEY));
    }

    @Test
    void doesNotTrustOrReflectClientSuppliedRequestId() throws ServletException, IOException {
        MockHttpServletRequest request = new MockHttpServletRequest();
        request.addHeader(RequestCorrelationIdFilter.HEADER_NAME, "client-controlled-value");
        MockHttpServletResponse response = new MockHttpServletResponse();

        filter.doFilter(request, response, (servletRequest, servletResponse) -> { });

        assertNotEquals("client-controlled-value", response.getHeader(RequestCorrelationIdFilter.HEADER_NAME));
        assertDoesNotThrow(() -> UUID.fromString(response.getHeader(RequestCorrelationIdFilter.HEADER_NAME)));
    }

    @Test
    void restoresExistingMdcValueAfterRequest() throws ServletException, IOException {
        MDC.put(RequestCorrelationIdFilter.MDC_KEY, "outer-context");
        MockHttpServletRequest request = new MockHttpServletRequest();
        MockHttpServletResponse response = new MockHttpServletResponse();

        filter.doFilter(request, response, (servletRequest, servletResponse) -> {
            assertNotEquals("outer-context", MDC.get(RequestCorrelationIdFilter.MDC_KEY));
        });

        assertEquals("outer-context", MDC.get(RequestCorrelationIdFilter.MDC_KEY));
    }
}
