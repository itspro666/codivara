package com.backendatlas.content.importer;

import org.apache.pdfbox.Loader;
import org.apache.pdfbox.pdmodel.PDDocument;
import org.apache.pdfbox.text.PDFTextStripper;
import org.springframework.stereotype.Component;

import java.io.IOException;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/**
 * Deterministic text-first PDF extraction. It deliberately does not invent
 * semantic lessons: the extracted sections remain drafts until an administrator
 * reviews and enriches them through the existing editorial workflow.
 */
@Component
public class CurriculumPdfExtractor {
    private static final int MIN_EXTRACTED_CHARACTERS = 80;
    private static final Pattern CHAPTER_PATTERN = Pattern.compile(
            "^(?:(chapter|unit|module|part)\\s*(?:[0-9]+)?\\s*[:.\\-]?\\s+)(.+)$",
            Pattern.CASE_INSENSITIVE);
    private static final Pattern SUBTOPIC_PATTERN = Pattern.compile(
            "^(\\d+(?:\\.\\d+)+)[.)]?\\s+(.+)$");
    private static final Pattern NUMBERED_CHAPTER_PATTERN = Pattern.compile(
            "^(\\d+)[.)]\\s+(.+)$");
    private static final Pattern MARKDOWN_HEADING_PATTERN = Pattern.compile("^(#{1,3})\\s+(.+)$");
    private static final Pattern CODE_BLOCK_PATTERN = Pattern.compile("(?s)```(?:[A-Za-z0-9_+#.-]+)?\\s*\\R(.*?)```");
    private static final Pattern OUTPUT_PATTERN = Pattern.compile(
            "(?is)(?:expected\\s+output|sample\\s+output|output)\\s*[:\\-]\\s*(.+?)(?:\\R\\s*\\R|$)");

    public CurriculumPdfExtraction extract(byte[] pdfBytes) {
        if (pdfBytes == null || pdfBytes.length == 0) {
            throw new CurriculumPdfExtractionException("EMPTY_FILE", "The uploaded PDF is empty.");
        }
        if (!hasPdfSignature(pdfBytes)) {
            throw new CurriculumPdfExtractionException("INVALID_PDF_SIGNATURE", "The uploaded file is not a PDF.");
        }

        try (PDDocument document = Loader.loadPDF(pdfBytes)) {
            if (document.isEncrypted()) {
                throw new CurriculumPdfExtractionException("ENCRYPTED_PDF",
                        "Encrypted PDFs are not processed. Upload an unlocked text-based PDF.");
            }
            int pageCount = document.getNumberOfPages();
            if (pageCount == 0) {
                throw new CurriculumPdfExtractionException("EMPTY_PDF", "The PDF does not contain any pages.");
            }

            PDFTextStripper stripper = new PDFTextStripper();
            stripper.setSortByPosition(true);
            List<PageText> pages = new ArrayList<>();
            int characters = 0;
            for (int page = 1; page <= pageCount; page++) {
                stripper.setStartPage(page);
                stripper.setEndPage(page);
                String text = normalizePageText(stripper.getText(document));
                characters += text.length();
                pages.add(new PageText(page, text));
            }
            if (characters < MIN_EXTRACTED_CHARACTERS) {
                throw new CurriculumPdfExtractionException("INSUFFICIENT_TEXT",
                        "The PDF appears to be scanned or image-only. Text extraction found too little text to build a safe preview.");
            }
            return new CurriculumPdfExtraction(pageCount, characters, sections(pages));
        } catch (CurriculumPdfExtractionException ex) {
            throw ex;
        } catch (IOException ex) {
            throw new CurriculumPdfExtractionException("MALFORMED_PDF",
                    "The PDF could not be read safely. Upload a valid, non-encrypted text-based PDF.", ex);
        }
    }

    private List<ExtractedSection> sections(List<PageText> pages) {
        List<MutableSection> raw = new ArrayList<>();
        MutableSection current = null;
        MutableSection currentChapter = null;
        for (PageText page : pages) {
            for (String sourceLine : page.text().split("\\R")) {
                String line = sourceLine.trim();
                if (line.isBlank()) {
                    if (current != null) current.append("");
                    continue;
                }
                Heading heading = heading(line, currentChapter != null);
                if (heading != null) {
                    if (current != null) {
                        current.endPage = page.page();
                        raw.add(current);
                    }
                    current = new MutableSection(heading.chapter() ? "CHAPTER" : "SUBTOPIC", heading.title(), page.page());
                    if (heading.chapter()) {
                        currentChapter = current;
                    } else if (currentChapter == null) {
                        currentChapter = new MutableSection("CHAPTER", "Imported curriculum", page.page());
                        raw.add(currentChapter);
                        current.parentTitle = currentChapter.title;
                    } else {
                        current.parentTitle = currentChapter.title;
                    }
                    continue;
                }
                if (current == null) {
                    current = new MutableSection("SUBTOPIC", "Overview", page.page());
                    currentChapter = new MutableSection("CHAPTER", "Imported curriculum", page.page());
                    raw.add(currentChapter);
                    current.parentTitle = currentChapter.title;
                }
                current.append(line);
                current.endPage = page.page();
            }
        }
        if (current != null) raw.add(current);
        return normalizeSections(raw);
    }

    private List<ExtractedSection> normalizeSections(List<MutableSection> raw) {
        List<ExtractedSection> result = new ArrayList<>();
        List<MutableSection> chapters = raw.stream().filter(section -> "CHAPTER".equals(section.type)).toList();
        if (chapters.isEmpty()) {
            MutableSection chapter = new MutableSection("CHAPTER", "Imported curriculum", 1);
            chapter.endPage = raw.stream().mapToInt(section -> section.endPage).max().orElse(1);
            raw.add(0, chapter);
            chapters = List.of(chapter);
        }
        MutableSection activeChapter = null;
        java.util.Set<String> chapterSlugsWithSubtopics = new java.util.HashSet<>();
        for (MutableSection section : raw) {
            if ("CHAPTER".equals(section.type)) {
                activeChapter = section;
                String chapterSlug = slug(section.title);
                result.add(new ExtractedSection("CHAPTER", section.title, chapterSlug, "CHAPTER:" + chapterSlug,
                        null, section.startPage, Math.max(section.startPage, section.endPage),
                        section.text(), extractCode(section.text()), extractOutput(section.text())));
                continue;
            }
            if (section.text().isBlank()) continue;
            String chapterSlug = slug(activeChapter == null ? "imported-curriculum" : activeChapter.title);
            String itemSlug = slug(section.title);
            chapterSlugsWithSubtopics.add(chapterSlug);
            result.add(new ExtractedSection("SUBTOPIC", section.title, itemSlug,
                    "SUBTOPIC:" + chapterSlug + ":" + itemSlug, chapterSlug,
                    section.startPage, Math.max(section.startPage, section.endPage), section.text(),
                    extractCode(section.text()), extractOutput(section.text())));
        }

        for (ExtractedSection chapter : result.stream().filter(item -> "CHAPTER".equals(item.itemType())).toList()) {
            if (chapterSlugsWithSubtopics.contains(chapter.slug())) continue;
            String itemSlug = "overview";
            result.add(new ExtractedSection("SUBTOPIC", "Overview", itemSlug,
                    "SUBTOPIC:" + chapter.slug() + ":" + itemSlug, chapter.slug(),
                    chapter.sourcePageStart(), chapter.sourcePageEnd(), chapter.content(),
                    chapter.codeExamples(), chapter.expectedOutput()));
        }
        return result;
    }

    private Heading heading(String line, boolean hasChapter) {
        String clean = line.replaceFirst("^#+\\s*", "").trim();
        Matcher chapter = CHAPTER_PATTERN.matcher(clean);
        if (chapter.matches()) return new Heading(true, cleanHeading(chapter.group(2)));
        Matcher subtopic = SUBTOPIC_PATTERN.matcher(clean);
        if (subtopic.matches()) return new Heading(false, cleanHeading(subtopic.group(2)));
        Matcher numberedChapter = NUMBERED_CHAPTER_PATTERN.matcher(clean);
        if (numberedChapter.matches() && !hasChapter && isShortHeading(numberedChapter.group(2)))
            return new Heading(true, cleanHeading(numberedChapter.group(2)));
        Matcher markdown = MARKDOWN_HEADING_PATTERN.matcher(line);
        if (markdown.matches() && (markdown.group(1).length() <= 2 || !hasChapter))
            return new Heading(markdown.group(1).length() == 1 || !hasChapter, cleanHeading(markdown.group(2)));
        return null;
    }

    private boolean isShortHeading(String value) {
        return value.length() >= 3 && value.length() <= 140 && !value.endsWith(";") && !value.contains("{");
    }

    private String cleanHeading(String value) {
        return value.replaceAll("\\s+", " ").replaceAll("[:.]+$", "").trim();
    }

    private String normalizePageText(String text) {
        return text == null ? "" : text.replace('\u0000', ' ').replaceAll("[ \\t]+", " ").trim();
    }

    private String extractCode(String text) {
        Matcher matcher = CODE_BLOCK_PATTERN.matcher(text);
        StringBuilder code = new StringBuilder();
        while (matcher.find()) {
            if (code.length() > 0) code.append("\\n\\n");
            code.append(matcher.group(1).trim());
        }
        return code.toString();
    }

    private String extractOutput(String text) {
        Matcher matcher = OUTPUT_PATTERN.matcher(text);
        return matcher.find() ? matcher.group(1).trim() : "";
    }

    private String slug(String value) {
        String slug = value.toLowerCase(Locale.ROOT).replaceAll("[^a-z0-9]+", "-").replaceAll("(^-|-$)", "");
        return slug.isBlank() ? "imported-section" : slug;
    }

    private boolean hasPdfSignature(byte[] bytes) {
        return bytes.length >= 5 && bytes[0] == '%' && bytes[1] == 'P' && bytes[2] == 'D' && bytes[3] == 'F' && bytes[4] == '-';
    }

    private record PageText(int page, String text) {}
    private record Heading(boolean chapter, String title) {}

    private static final class MutableSection {
        private final String type;
        private final String title;
        private final int startPage;
        private int endPage;
        private String parentTitle;
        private final StringBuilder text = new StringBuilder();

        private MutableSection(String type, String title, int startPage) {
            this.type = type;
            this.title = title;
            this.startPage = startPage;
            this.endPage = startPage;
        }

        private void append(String line) {
            if (text.length() > 0) text.append('\n');
            text.append(line);
        }

        private String text() { return text.toString().trim(); }
    }

    public record CurriculumPdfExtraction(int pageCount, int extractedCharacters, List<ExtractedSection> sections) {}

    public record ExtractedSection(String itemType, String title, String slug, String identityKey,
                                   String parentSlug, int sourcePageStart, int sourcePageEnd,
                                   String content, String codeExamples, String expectedOutput) {}

    public static class CurriculumPdfExtractionException extends RuntimeException {
        private final String code;

        public CurriculumPdfExtractionException(String code, String message) {
            super(message);
            this.code = code;
        }

        public CurriculumPdfExtractionException(String code, String message, Throwable cause) {
            super(message, cause);
            this.code = code;
        }

        public String code() { return code; }
    }
}
