package com.backendatlas.content.importer;

import org.apache.pdfbox.pdmodel.PDDocument;
import org.apache.pdfbox.pdmodel.PDPage;
import org.apache.pdfbox.pdmodel.PDPageContentStream;
import org.apache.pdfbox.pdmodel.font.PDType1Font;
import org.apache.pdfbox.pdmodel.font.Standard14Fonts;
import org.junit.jupiter.api.Test;

import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.util.List;

import static org.junit.jupiter.api.Assertions.*;

class CurriculumPdfExtractorTest {
    private final CurriculumPdfExtractor extractor = new CurriculumPdfExtractor();

    @Test
    void extractsChaptersSubtopicsAndPageProvenanceForAnyLanguage() throws IOException {
        byte[] pdf = pdf(List.of(
                List.of("Chapter 1: Java Basics", "1.1 Variables", "Typed variables hold values.", "Expected output: 42"),
                List.of("Chapter 2: Python Basics", "2.1 Functions", "Functions group reusable behavior.")
        ));

        CurriculumPdfExtractor.CurriculumPdfExtraction result = extractor.extract(pdf);

        assertEquals(2, result.pageCount());
        assertTrue(result.extractedCharacters() > 80);
        assertEquals(4, result.sections().size());
        assertEquals("CHAPTER", result.sections().getFirst().itemType());
        assertEquals("Java Basics", result.sections().getFirst().title());
        assertEquals(1, result.sections().get(1).sourcePageStart());
        assertEquals("Python Basics", result.sections().get(2).title());
        assertEquals(2, result.sections().getLast().sourcePageStart());
        assertEquals("python-basics", result.sections().getLast().parentSlug());
        assertTrue(result.sections().get(1).identityKey().contains("java-basics"));
    }

    @Test
    void rejectsNonPdfBytesBeforeParsing() {
        CurriculumPdfExtractor.CurriculumPdfExtractionException error = assertThrows(
                CurriculumPdfExtractor.CurriculumPdfExtractionException.class,
                () -> extractor.extract("not a pdf".getBytes()));

        assertEquals("INVALID_PDF_SIGNATURE", error.code());
    }

    @Test
    void reportsImageOnlyOrEmptyTextPdfInsteadOfCreatingIncompleteLessons() throws IOException {
        byte[] pdf;
        try (PDDocument document = new PDDocument(); ByteArrayOutputStream output = new ByteArrayOutputStream()) {
            document.addPage(new PDPage());
            document.save(output);
            pdf = output.toByteArray();
        }

        CurriculumPdfExtractor.CurriculumPdfExtractionException error = assertThrows(
                CurriculumPdfExtractor.CurriculumPdfExtractionException.class,
                () -> extractor.extract(pdf));

        assertEquals("INSUFFICIENT_TEXT", error.code());
        assertTrue(error.getMessage().contains("image-only"));
    }

    private byte[] pdf(List<List<String>> pages) throws IOException {
        try (PDDocument document = new PDDocument(); ByteArrayOutputStream output = new ByteArrayOutputStream()) {
            PDType1Font font = new PDType1Font(Standard14Fonts.FontName.HELVETICA);
            for (List<String> lines : pages) {
                PDPage page = new PDPage();
                document.addPage(page);
                try (PDPageContentStream stream = new PDPageContentStream(document, page)) {
                    stream.beginText();
                    stream.setFont(font, 12);
                    stream.newLineAtOffset(48, 740);
                    for (String line : lines) {
                        stream.showText(line);
                        stream.newLineAtOffset(0, -18);
                    }
                    stream.endText();
                }
            }
            document.save(output);
            return output.toByteArray();
        }
    }
}
