package com.backendatlas.dsa;

import com.fasterxml.jackson.databind.ObjectMapper;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Component;

import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.net.http.HttpResponse.BodySubscriber;
import java.nio.ByteBuffer;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.time.Duration;
import java.util.List;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.CompletionStage;
import java.util.concurrent.Flow;
import java.util.concurrent.Semaphore;
import java.util.concurrent.TimeUnit;

/** Client for a separately hosted, isolated execution service. Never executes untrusted code in the API process. */
@Component
public class DsaRunnerClient {
    private static final int MAX_RESPONSE_BYTES = 6 * 1024 * 1024;
    private final DsaJudgeProperties properties;
    private final ObjectMapper mapper;
    private final HttpClient client;
    private final Semaphore inFlight;
    private static final long READINESS_CACHE_NANOS = Duration.ofSeconds(2).toNanos();
    private final Object readinessLock = new Object();
    private volatile long lastReadinessCheckNanos = Long.MIN_VALUE;
    private volatile boolean lastReadinessResult;

    @Autowired
    public DsaRunnerClient(DsaJudgeProperties properties, ObjectMapper mapper) {
        this(properties, mapper, null);
    }

    /** Package-private HTTP-client seam for deterministic protocol tests; production always builds a no-redirect client. */
    DsaRunnerClient(DsaJudgeProperties properties, ObjectMapper mapper, HttpClient testClient) {
        this.properties = properties;
        this.mapper = mapper;
        int connectTimeout = Math.max(250, Math.min(properties.getConnectTimeoutMillis(), 5000));
        this.client = testClient != null ? testClient : HttpClient.newBuilder()
            .connectTimeout(Duration.ofMillis(connectTimeout))
            .followRedirects(HttpClient.Redirect.NEVER)
            .build();
        int concurrency = Math.max(1, Math.min(properties.getMaxConcurrentSubmissions(), 16));
        this.inFlight = new Semaphore(concurrency, true);
    }

    public RunnerResponse execute(RunnerRequest payload) {
        if (!properties.isRunnerConfigured()) {
            throw new RunnerUnavailableException("The secure code runner is not configured.");
        }
        URI endpoint = endpointUri(properties.getRunnerUrl(), "/v1/execute");
        boolean acquired = false;
        try {
            acquired = inFlight.tryAcquire(250, TimeUnit.MILLISECONDS);
            if (!acquired) {
                throw new RunnerUnavailableException("The secure runner is at its concurrency limit.");
            }
            byte[] body = mapper.writeValueAsBytes(payload);
            HttpRequest request = HttpRequest.newBuilder(endpoint)
                .timeout(Duration.ofSeconds(Math.max(5, Math.min(properties.getRequestTimeoutSeconds(), 60))))
                .header("Authorization", "Bearer " + properties.getRunnerToken())
                .header("Content-Type", "application/json")
                .header("Accept", "application/json")
                .header("X-Codivara-Runner-Protocol", "1")
                .POST(HttpRequest.BodyPublishers.ofByteArray(body))
                .build();
            // Buffer through a bounded BodySubscriber rather than returning an InputStream.
            // With ofInputStream(), send() may return as soon as headers arrive and a later
            // read can block outside HttpRequest.timeout. This subscriber completes only
            // after the entire bounded response body has arrived, keeping the request
            // deadline effective for a slow or stalled runner response.
            HttpResponse<byte[]> response = client.send(
                request, responseInfo -> new BoundedBodySubscriber(MAX_RESPONSE_BYTES));
            byte[] responseBytes = response.body();
            if (responseBytes.length > MAX_RESPONSE_BYTES) {
                throw new RunnerUnavailableException("The secure runner returned an oversized response.");
            }
            if (response.statusCode() != 200) {
                throw new RunnerUnavailableException("The secure runner is temporarily unavailable.");
            }
            RunnerResponse result = mapper.readValue(responseBytes, RunnerResponse.class);
            if (result == null || result.compileStatus() == null) {
                throw new RunnerUnavailableException("The secure runner returned an invalid response.");
            }
            String compileStatus = result.compileStatus();
            if (!"SUCCESS".equals(compileStatus) && !"COMPILE_ERROR".equals(compileStatus)) {
                throw new RunnerUnavailableException("The secure runner returned an unsupported compile status.");
            }
            if ("SUCCESS".equals(compileStatus) && result.results() == null) {
                throw new RunnerUnavailableException("The secure runner omitted testcase results.");
            }
            return result;
        } catch (RunnerUnavailableException ex) {
            throw ex;
        } catch (InterruptedException ex) {
            Thread.currentThread().interrupt();
            throw new RunnerUnavailableException("The secure runner request was interrupted.");
        } catch (IOException | RuntimeException ex) {
            if (hasCause(ex, ResponseTooLargeException.class)) {
                throw new RunnerUnavailableException("The secure runner returned an oversized response.");
            }
            throw new RunnerUnavailableException("The secure runner could not complete the request.");
        } finally {
            if (acquired) inFlight.release();
        }
    }


    /**
     * Checks the runner's authenticated deployment readiness endpoint. This is a
     * bounded health probe only; it never sends learner source or input data.
     */
    public boolean isReady() {
        if (!properties.isRunnerConfigured()) return false;
        long now = System.nanoTime();
        long checkedAt = lastReadinessCheckNanos;
        if (checkedAt != Long.MIN_VALUE && now - checkedAt < READINESS_CACHE_NANOS) {
            return lastReadinessResult;
        }
        synchronized (readinessLock) {
            now = System.nanoTime();
            checkedAt = lastReadinessCheckNanos;
            if (checkedAt != Long.MIN_VALUE && now - checkedAt < READINESS_CACHE_NANOS) {
                return lastReadinessResult;
            }
            boolean ready = probeReadinessEndpoint();
            lastReadinessResult = ready;
            lastReadinessCheckNanos = System.nanoTime();
            return ready;
        }
    }

    private boolean probeReadinessEndpoint() {
        try {
            URI endpoint = endpointUri(properties.getRunnerUrl(), "/internal/readyz");
            HttpRequest request = HttpRequest.newBuilder(endpoint)
                .timeout(Duration.ofSeconds(5))
                .header("Authorization", "Bearer " + properties.getRunnerToken())
                .header("Accept", "application/json")
                .header("X-Codivara-Runner-Protocol", "1")
                .GET()
                .build();
            HttpResponse<byte[]> response = client.send(
                request, info -> new BoundedBodySubscriber(1024));
            if (response.statusCode() != 200 || response.body().length > 1024) return false;
            var payload = mapper.readTree(response.body());
            return payload != null && "ready".equals(payload.path("status").asText());
        } catch (InterruptedException ex) {
            Thread.currentThread().interrupt();
            return false;
        } catch (IOException | RuntimeException ex) {
            return false;
        }
    }

    /**
     * Incrementally copies the HTTP body while enforcing the protocol response ceiling.
     * Completion occurs only once the complete body arrives, so the HttpRequest timeout
     * applies while the service is streaming the body rather than only until its headers.
     */
    static final class BoundedBodySubscriber implements BodySubscriber<byte[]> {
        private final int maxBytes;
        private final ByteArrayOutputStream buffer = new ByteArrayOutputStream();
        private final CompletableFuture<byte[]> body = new CompletableFuture<>();
        private Flow.Subscription subscription;
        private boolean finished;

        BoundedBodySubscriber(int maxBytes) {
            if (maxBytes < 1) throw new IllegalArgumentException("maxBytes must be positive");
            this.maxBytes = maxBytes;
        }

        @Override
        public CompletionStage<byte[]> getBody() {
            return body;
        }

        @Override
        public void onSubscribe(Flow.Subscription incoming) {
            if (subscription != null || finished) {
                incoming.cancel();
                return;
            }
            subscription = incoming;
            incoming.request(1);
        }

        @Override
        public void onNext(List<ByteBuffer> chunks) {
            if (finished) return;
            for (ByteBuffer chunk : chunks) {
                int chunkSize = chunk.remaining();
                if (chunkSize > maxBytes - buffer.size()) {
                    finished = true;
                    subscription.cancel();
                    body.completeExceptionally(new ResponseTooLargeException());
                    return;
                }
                byte[] bytes = new byte[chunkSize];
                chunk.get(bytes);
                buffer.write(bytes, 0, bytes.length);
            }
            subscription.request(1);
        }

        @Override
        public void onError(Throwable error) {
            if (finished) return;
            finished = true;
            body.completeExceptionally(error);
        }

        @Override
        public void onComplete() {
            if (finished) return;
            finished = true;
            body.complete(buffer.toByteArray());
        }
    }

    private boolean hasCause(Throwable error, Class<? extends Throwable> type) {
        for (Throwable current = error; current != null; current = current.getCause()) {
            if (type.isInstance(current)) return true;
        }
        return false;
    }

    static final class ResponseTooLargeException extends IOException {
        ResponseTooLargeException() {
            super("Runner response exceeded the configured byte limit.");
        }
    }

    private URI endpointUri(String configured, String endpointPath) {
        try {
            URI base = URI.create(configured);
            String scheme = base.getScheme();
            if (!("https".equalsIgnoreCase(scheme)) ||
                base.getHost() == null || base.getUserInfo() != null || base.getQuery() != null || base.getFragment() != null) {
                throw new IllegalArgumentException("Invalid runner URL");
            }
            String path = base.getPath() == null ? "" : base.getPath().replaceAll("/$", "");
            return URI.create(base.getScheme() + "://" + base.getRawAuthority() + path + endpointPath);
        } catch (RuntimeException ex) {
            throw new RunnerUnavailableException("The secure runner URL is invalid.");
        }
    }

    public record RunnerRequest(
        String submissionId,
        String language,
        String languageVersion,
        String sourceCode,
        List<RunnerTestCase> tests,
        RunnerLimits limits
    ) {}
    public record RunnerTestCase(long testCaseId, String stdin) {}
    public record RunnerLimits(int timeLimitMs, int memoryLimitMb, int outputLimitBytes, int compileTimeoutMs) {}
    public record RunnerResponse(String compileStatus, String compilerMessage, List<RunnerTestResult> results) {}
    public record RunnerTestResult(long testCaseId, String status, String stdout, String stderr,
                                   Integer exitCode, Integer executionTimeMs, Integer memoryMb) {}

    public static class RunnerUnavailableException extends RuntimeException {
        public RunnerUnavailableException(String message) { super(message); }
    }
}
