package com.backendatlas.dsa;

import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

class DsaOutputComparatorTest {
    @Test
    void acceptsPlatformLineEndingsAndTrailingWhitespace() {
        assertTrue(DsaOutputComparator.matches("alpha  \r\nbeta\t\r\n", "alpha\nbeta"));
    }

    @Test
    void preservesLeadingWhitespaceAndInternalSpacing() {
        assertFalse(DsaOutputComparator.matches(" alpha\nbeta  gamma", "alpha\nbeta gamma"));
    }

    @Test
    void doesNotIgnoreDifferentValuesOrLineOrder() {
        assertFalse(DsaOutputComparator.matches("2\n1", "1\n2"));
        assertFalse(DsaOutputComparator.matches("5", "6"));
    }

    @Test
    void treatsNullAsEmptyOnlyWhenExpectedOutputIsEmpty() {
        assertTrue(DsaOutputComparator.matches(null, ""));
        assertFalse(DsaOutputComparator.matches(null, "0"));
    }

    @Test
    void handlesCrOnlyLineEndingsWithoutReorderingLines() {
        assertTrue(DsaOutputComparator.matches("one\rtwo\rthree", "one\ntwo\nthree"));
        assertFalse(DsaOutputComparator.matches("one\rthree\rtwo", "one\ntwo\nthree"));
    }

    @Test
    void keepsUnicodeAndLeadingWhitespaceSignificant() {
        assertTrue(DsaOutputComparator.matches("π  \n你好\n", "π\n你好"));
        assertFalse(DsaOutputComparator.matches("π\n你好", "π\n你好!"));
        assertFalse(DsaOutputComparator.matches("  value", "value"));
    }

    @Test
    void allowsEmptyOutputWithAnyLineEndingOnly() {
        assertTrue(DsaOutputComparator.matches("\r\n", ""));
        assertTrue(DsaOutputComparator.matches("\n\n", ""));
        assertFalse(DsaOutputComparator.matches("\n0", ""));
    }
}
