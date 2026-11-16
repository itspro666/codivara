package com.backendatlas.dsa;

import org.springframework.boot.context.properties.ConfigurationProperties;
import org.springframework.stereotype.Component;

import java.net.URI;

@Component
@ConfigurationProperties(prefix = "app.dsa-judge")
public class DsaJudgeProperties {
    private boolean enabled;
    private String runnerUrl = "";
    private String runnerToken = "";
    private int connectTimeoutMillis = 1500;
    private int requestTimeoutSeconds = 30;
    private int maxSubmissionsPerMinute = 3;
    private int maxSubmissionsPerDay = 30;
    private int maxConcurrentSubmissions = 4;
    private int playgroundMaxRunsPerMinute = 2;
    private int playgroundMaxRunsPerDay = 20;
    private int playgroundTimeLimitMs = 3000;
    private int playgroundMemoryLimitMb = 128;
    private int playgroundOutputLimitBytes = 16_384;
    private int playgroundCompileTimeoutMs = 10_000;

    public boolean isEnabled() { return enabled; }
    public void setEnabled(boolean enabled) { this.enabled = enabled; }
    public String getRunnerUrl() { return runnerUrl; }
    public void setRunnerUrl(String runnerUrl) { this.runnerUrl = runnerUrl == null ? "" : runnerUrl.trim(); }
    public String getRunnerToken() { return runnerToken; }
    public void setRunnerToken(String runnerToken) { this.runnerToken = runnerToken == null ? "" : runnerToken.trim(); }
    public int getConnectTimeoutMillis() { return connectTimeoutMillis; }
    public void setConnectTimeoutMillis(int connectTimeoutMillis) { this.connectTimeoutMillis = connectTimeoutMillis; }
    public int getRequestTimeoutSeconds() { return requestTimeoutSeconds; }
    public void setRequestTimeoutSeconds(int requestTimeoutSeconds) { this.requestTimeoutSeconds = requestTimeoutSeconds; }
    public int getMaxSubmissionsPerMinute() { return maxSubmissionsPerMinute; }
    public void setMaxSubmissionsPerMinute(int value) { this.maxSubmissionsPerMinute = value; }
    public int getMaxSubmissionsPerDay() { return maxSubmissionsPerDay; }
    public void setMaxSubmissionsPerDay(int value) { this.maxSubmissionsPerDay = value; }
    public int getMaxConcurrentSubmissions() { return maxConcurrentSubmissions; }
    public void setMaxConcurrentSubmissions(int value) { this.maxConcurrentSubmissions = value; }
    public int getPlaygroundMaxRunsPerMinute() { return playgroundMaxRunsPerMinute; }
    public void setPlaygroundMaxRunsPerMinute(int value) { this.playgroundMaxRunsPerMinute = value; }
    public int getPlaygroundMaxRunsPerDay() { return playgroundMaxRunsPerDay; }
    public void setPlaygroundMaxRunsPerDay(int value) { this.playgroundMaxRunsPerDay = value; }
    public int getPlaygroundTimeLimitMs() { return playgroundTimeLimitMs; }
    public void setPlaygroundTimeLimitMs(int value) { this.playgroundTimeLimitMs = value; }
    public int getPlaygroundMemoryLimitMb() { return playgroundMemoryLimitMb; }
    public void setPlaygroundMemoryLimitMb(int value) { this.playgroundMemoryLimitMb = value; }
    public int getPlaygroundOutputLimitBytes() { return playgroundOutputLimitBytes; }
    public void setPlaygroundOutputLimitBytes(int value) { this.playgroundOutputLimitBytes = value; }
    public int getPlaygroundCompileTimeoutMs() { return playgroundCompileTimeoutMs; }
    public void setPlaygroundCompileTimeoutMs(int value) { this.playgroundCompileTimeoutMs = value; }

    public boolean isRunnerConfigured() {
        if (!enabled || runnerUrl.isBlank() || runnerToken.length() < 32) return false;
        try {
            URI uri = URI.create(runnerUrl);
            return "https".equalsIgnoreCase(uri.getScheme()) && uri.getHost() != null &&
                uri.getUserInfo() == null && uri.getQuery() == null && uri.getFragment() == null;
        } catch (RuntimeException ex) {
            return false;
        }
    }
}
