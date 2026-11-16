package com.backendatlas.dsa;

import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

class DsaJudgePropertiesTest {
    @Test
    void judgeIsDisabledAndUnconfiguredByDefault() {
        DsaJudgeProperties properties = new DsaJudgeProperties();
        assertFalse(properties.isEnabled());
        assertFalse(properties.isRunnerConfigured());
    }

    @Test
    void requiresHttpsAndLongRunnerToken() {
        DsaJudgeProperties properties = configured("http://runner.example.test", "x".repeat(40));
        assertFalse(properties.isRunnerConfigured());

        properties = configured("https://runner.example.test", "short-token");
        assertFalse(properties.isRunnerConfigured());

        properties = configured("https://runner.example.test", "x".repeat(40));
        assertTrue(properties.isRunnerConfigured());
    }

    @Test
    void rejectsRunnerUrlsWithCredentialsQueryOrFragment() {
        for (String url : new String[] {
            "https://user:pass@runner.example.test",
            "https://runner.example.test?token=unsafe",
            "https://runner.example.test#fragment",
            "not a url"
        }) {
            DsaJudgeProperties properties = configured(url, "x".repeat(40));
            assertFalse(properties.isRunnerConfigured(), url);
        }
    }

    @Test
    void normalizesNullAndWhitespaceConfiguration() {
        DsaJudgeProperties properties = new DsaJudgeProperties();
        properties.setRunnerUrl("  https://runner.example.test  ");
        properties.setRunnerToken("  " + "x".repeat(40) + "  ");
        properties.setEnabled(true);
        assertEquals("https://runner.example.test", properties.getRunnerUrl());
        assertTrue(properties.isRunnerConfigured());
        properties.setRunnerUrl(null);
        properties.setRunnerToken(null);
        assertEquals("", properties.getRunnerUrl());
        assertEquals("", properties.getRunnerToken());
        assertFalse(properties.isRunnerConfigured());
    }

    private DsaJudgeProperties configured(String url, String token) {
        DsaJudgeProperties properties = new DsaJudgeProperties();
        properties.setEnabled(true);
        properties.setRunnerUrl(url);
        properties.setRunnerToken(token);
        return properties;
    }
}
