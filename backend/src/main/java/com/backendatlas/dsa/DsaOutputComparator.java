package com.backendatlas.dsa;

/** Deterministic stdout comparison: normalize line endings and trailing whitespace only. */
public final class DsaOutputComparator {
    private DsaOutputComparator() {}

    public static boolean matches(String actual, String expected) {
        return normalize(actual).equals(normalize(expected));
    }

    private static String normalize(String value) {
        String normalized = (value == null ? "" : value).replace("\r\n", "\n").replace('\r', '\n');
        String[] lines = normalized.split("\n", -1);
        for (int i = 0; i < lines.length; i++) lines[i] = lines[i].stripTrailing();
        String joined = String.join("\n", lines);
        while (joined.endsWith("\n")) joined = joined.substring(0, joined.length() - 1);
        return joined;
    }
}
