package com.backendatlas.dsa;

import com.backendatlas.dsa.DsaRunnerClient.RunnerRequest;
import com.backendatlas.dsa.DsaRunnerClient.RunnerTestCase;
import com.fasterxml.jackson.databind.ObjectMapper;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

import java.io.IOException;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.ByteBuffer;
import java.nio.charset.StandardCharsets;
import java.util.List;
import java.util.concurrent.CompletionException;
import java.util.concurrent.Flow;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.*;

class DsaRunnerClientTest {
    private static final String TOKEN = "test-runner-token-that-is-longer-than-32-bytes";
    private DsaJudgeProperties properties;
    private HttpClient http;
    private ObjectMapper mapper;
    private DsaRunnerClient runner;

    @BeforeEach
    void setUp() {
        properties = new DsaJudgeProperties();
        properties.setEnabled(true);
        properties.setRunnerUrl("https://runner.example.test/root/");
        properties.setRunnerToken(TOKEN);
        http = mock(HttpClient.class);
        mapper = new ObjectMapper();
        runner = new DsaRunnerClient(properties, mapper, http);
    }

    @Test
    void sendsAuthenticatedV1RequestAndParsesRunnerResult() throws Exception {
        String json = """
            {"compileStatus":"SUCCESS","compilerMessage":"","results":[
              {"testCaseId":91,"status":"COMPLETED","stdout":"42\\n","stderr":"","exitCode":0,"executionTimeMs":8,"memoryMb":12}
            ]}
            """;
        whenResponse(200, json.getBytes(StandardCharsets.UTF_8));

        var response = runner.execute(request());

        assertEquals("SUCCESS", response.compileStatus());
        assertEquals(1, response.results().size());
        assertEquals(91L, response.results().getFirst().testCaseId());
        assertEquals("42\n", response.results().getFirst().stdout());

        var captor = org.mockito.ArgumentCaptor.forClass(HttpRequest.class);
        verify(http).send(captor.capture(), any());
        HttpRequest sent = captor.getValue();
        assertEquals("https://runner.example.test/root/v1/execute", sent.uri().toString());
        assertEquals("Bearer " + TOKEN, sent.headers().firstValue("Authorization").orElseThrow());
        assertEquals("1", sent.headers().firstValue("X-Codivara-Runner-Protocol").orElseThrow());
        assertEquals("application/json", sent.headers().firstValue("Content-Type").orElseThrow());
        assertTrue(sent.timeout().isPresent());
    }

    @Test
    void probesRunnerReadinessWithServiceAuthenticationWithoutSendingSource() throws Exception {
        whenResponse(200, "{\"status\":\"ready\"}".getBytes(StandardCharsets.UTF_8));

        assertTrue(runner.isReady());

        var captor = org.mockito.ArgumentCaptor.forClass(HttpRequest.class);
        verify(http).send(captor.capture(), any());
        HttpRequest sent = captor.getValue();
        assertEquals("https://runner.example.test/root/internal/readyz", sent.uri().toString());
        assertEquals("GET", sent.method());
        assertEquals("Bearer " + TOKEN, sent.headers().firstValue("Authorization").orElseThrow());
        assertFalse(sent.bodyPublisher().isPresent());
        assertTrue(sent.timeout().isPresent());
    }

    @Test
    void readinessProbeFailsClosedWhenRunnerIsUnavailable() throws Exception {
        whenResponse(503, "runner unavailable".getBytes(StandardCharsets.UTF_8));
        assertFalse(runner.isReady());
    }

    @Test
    void readinessProbeFailsClosedUnlessResponseExplicitlySaysReady() throws Exception {
        whenResponse(200, "{\"status\":\"not-ready\"}".getBytes(StandardCharsets.UTF_8));
        assertFalse(runner.isReady());
    }

    @Test
    void readinessProbeRejectsOversizedResponse() throws Exception {
        whenResponse(200, new byte[1025]);
        assertFalse(runner.isReady());
    }

    @Test
    void readinessProbeCachesTheBoundedHealthCheckBriefly() throws Exception {
        whenResponse(200, "{\"status\":\"ready\"}".getBytes(StandardCharsets.UTF_8));
        assertTrue(runner.isReady());
        assertTrue(runner.isReady());
        verify(http, times(1)).send(any(HttpRequest.class), any());
    }

    @Test
    void readinessProbeDoesNotCallAnInvalidOrUnconfiguredRunner() {
        properties.setEnabled(false);
        assertFalse(runner.isReady());
        verifyNoInteractions(http);
    }

    @Test
    void failsClosedOnRedirectAndNeverFollowsIt() throws Exception {
        whenResponse(302, "redirect".getBytes(StandardCharsets.UTF_8));
        assertThrows(DsaRunnerClient.RunnerUnavailableException.class, () -> runner.execute(request()));
        verify(http, times(1)).send(any(HttpRequest.class), any());
    }

    @Test
    void rejectsOversizedRunnerResponsesBeforeJsonParsing() throws Exception {
        whenResponse(200, new byte[6 * 1024 * 1024 + 1]);
        var error = assertThrows(DsaRunnerClient.RunnerUnavailableException.class, () -> runner.execute(request()));
        assertTrue(error.getMessage().contains("oversized"));
    }

    @Test
    void rejectsInvalidCompileStatusAndMissingSuccessResults() throws Exception {
        whenResponse(200, "{\"compileStatus\":\"UNKNOWN\",\"results\":[]}".getBytes(StandardCharsets.UTF_8));
        assertThrows(DsaRunnerClient.RunnerUnavailableException.class, () -> runner.execute(request()));

        whenResponse(200, "{\"compileStatus\":\"SUCCESS\"}".getBytes(StandardCharsets.UTF_8));
        assertThrows(DsaRunnerClient.RunnerUnavailableException.class, () -> runner.execute(request()));
    }

    @Test
    void doesNotCallExternalRunnerWhenConfigurationIsInvalid() {
        properties.setRunnerUrl("http://runner.example.test");
        assertThrows(DsaRunnerClient.RunnerUnavailableException.class, () -> runner.execute(request()));
        verifyNoInteractions(http);
    }

    @Test
    void boundedBodySubscriberCombinesChunksWithoutChangingTheirOrder() {
        DsaRunnerClient.BoundedBodySubscriber subscriber = new DsaRunnerClient.BoundedBodySubscriber(9);
        subscriber.onSubscribe(new Flow.Subscription() {
            @Override public void request(long n) { }
            @Override public void cancel() { fail("unexpected cancellation"); }
        });
        subscriber.onNext(List.of(ByteBuffer.wrap("safe".getBytes(StandardCharsets.UTF_8)),
            ByteBuffer.wrap(" body".getBytes(StandardCharsets.UTF_8))));
        subscriber.onComplete();

        assertArrayEquals("safe body".getBytes(StandardCharsets.UTF_8), subscriber.getBody().toCompletableFuture().join());
    }

    @Test
    void boundedBodySubscriberCancelsBeforeBufferingBytesBeyondTheResponseLimit() {
        boolean[] cancelled = {false};
        DsaRunnerClient.BoundedBodySubscriber subscriber = new DsaRunnerClient.BoundedBodySubscriber(4);
        subscriber.onSubscribe(new Flow.Subscription() {
            @Override public void request(long n) { }
            @Override public void cancel() { cancelled[0] = true; }
        });
        subscriber.onNext(List.of(ByteBuffer.wrap("12345".getBytes(StandardCharsets.UTF_8))));

        assertTrue(cancelled[0]);
        CompletionException exception = assertThrows(CompletionException.class,
            () -> subscriber.getBody().toCompletableFuture().join());
        assertInstanceOf(DsaRunnerClient.ResponseTooLargeException.class, exception.getCause());
    }

    @Test
    void boundedBodySubscriberPropagatesTransportFailures() {
        DsaRunnerClient.BoundedBodySubscriber subscriber = new DsaRunnerClient.BoundedBodySubscriber(4);
        subscriber.onSubscribe(new Flow.Subscription() {
            @Override public void request(long n) { }
            @Override public void cancel() { }
        });
        IOException failure = new IOException("transport closed");
        subscriber.onError(failure);

        CompletionException exception = assertThrows(CompletionException.class,
            () -> subscriber.getBody().toCompletableFuture().join());
        assertSame(failure, exception.getCause());
    }

    private RunnerRequest request() {
        return new RunnerRequest("submission-uuid", "python", "Python 3.12", "print(42)",
            List.of(new RunnerTestCase(91L, "input\n")),
            new DsaRunnerClient.RunnerLimits(1000, 64, 16_384, 10_000));
    }

    @SuppressWarnings({"unchecked", "rawtypes"})
    private void whenResponse(int status, byte[] body) throws Exception {
        doAnswer(invocation -> {
            HttpResponse.BodyHandler<byte[]> handler = invocation.getArgument(1);
            HttpResponse.ResponseInfo responseInfo = mock(HttpResponse.ResponseInfo.class);
            when(responseInfo.statusCode()).thenReturn(status);
            HttpResponse.BodySubscriber<byte[]> subscriber = handler.apply(responseInfo);
            subscriber.onSubscribe(new Flow.Subscription() {
                @Override public void request(long n) { }
                @Override public void cancel() { }
            });
            subscriber.onNext(List.of(ByteBuffer.wrap(body)));
            subscriber.onComplete();
            byte[] receivedBody = subscriber.getBody().toCompletableFuture().join();

            HttpResponse<byte[]> response = mock(HttpResponse.class);
            when(response.statusCode()).thenReturn(status);
            when(response.body()).thenReturn(receivedBody);
            return response;
        }).when(http).send(any(HttpRequest.class), any(HttpResponse.BodyHandler.class));
    }
}
