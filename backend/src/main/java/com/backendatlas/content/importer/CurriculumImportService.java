package com.backendatlas.content.importer;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.dao.DuplicateKeyException;
import org.springframework.http.HttpStatus;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.support.GeneratedKeyHolder;
import org.springframework.jdbc.support.KeyHolder;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.multipart.MultipartFile;
import org.springframework.web.server.ResponseStatusException;

import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.nio.file.StandardOpenOption;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.sql.PreparedStatement;
import java.sql.Statement;
import java.sql.Timestamp;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.ZoneOffset;
import java.util.ArrayList;
import java.util.HexFormat;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;

@Service
public class CurriculumImportService {
    private static final List<String> CONTENT_CATEGORIES = List.of("LANGUAGE_REFERENCE", "TUTORIAL", "INTERVIEW");
    private static final List<String> DIFFICULTIES = List.of("BEGINNER", "INTERMEDIATE", "ADVANCED", "EXPERT");

    private final JdbcTemplate jdbc;
    private final CurriculumPdfExtractor extractor;
    private final Path storageRoot;
    private final long maxFileSizeBytes;

    public CurriculumImportService(JdbcTemplate jdbc, CurriculumPdfExtractor extractor,
                                   @Value("${app.curriculum-import.storage-path:./data/curriculum-imports}") String storagePath,
                                   @Value("${app.curriculum-import.max-file-size-bytes:26214400}") long maxFileSizeBytes) {
        this.jdbc = jdbc;
        this.extractor = extractor;
        this.storageRoot = Paths.get(storagePath).toAbsolutePath().normalize();
        this.maxFileSizeBytes = maxFileSizeBytes;
    }

    @Transactional
    public Map<String, Object> createImport(Long languageId, Long technologyId, String sourceTitle,
                                            String sourceEdition, String contentCategory, String languageVersion,
                                            MultipartFile file, String reviewer) {
        if (languageId == null) throw badRequest("languageId is required.");
        if (file == null || file.isEmpty()) throw badRequest("Upload a non-empty PDF file.");
        if (file.getSize() > maxFileSizeBytes) throw new ResponseStatusException(HttpStatus.PAYLOAD_TOO_LARGE,
                "The PDF exceeds the configured curriculum import size limit.");
        String category = normalizeCategory(contentCategory);
        String title = requiredText(sourceTitle, "sourceTitle");
        String filename = requiredText(file.getOriginalFilename(), "file name");
        String contentType = file.getContentType() == null ? "" : file.getContentType().toLowerCase(Locale.ROOT);
        if (!filename.toLowerCase(Locale.ROOT).endsWith(".pdf")
                || (!contentType.isBlank() && !List.of("application/pdf", "application/octet-stream").contains(contentType))) {
            throw new ResponseStatusException(HttpStatus.UNSUPPORTED_MEDIA_TYPE, "Only PDF uploads are supported.");
        }
        ensureLanguage(languageId);
        ensureTechnology(languageId, technologyId);

        byte[] bytes;
        try {
            bytes = file.getBytes();
        } catch (IOException ex) {
            throw new ResponseStatusException(HttpStatus.BAD_REQUEST, "The uploaded PDF could not be read.", ex);
        }
        if (bytes.length == 0 || bytes.length > maxFileSizeBytes)
            throw new ResponseStatusException(HttpStatus.PAYLOAD_TOO_LARGE, "The PDF exceeds the configured curriculum import size limit.");

        String hash = sha256(bytes);
        Map<String, Object> duplicate = findDuplicate(languageId, hash, category);
        if (duplicate != null) {
            duplicate.put("duplicate", true);
            return duplicate;
        }

        CurriculumPdfExtractor.CurriculumPdfExtraction extraction;
        try {
            extraction = extractor.extract(bytes);
        } catch (CurriculumPdfExtractor.CurriculumPdfExtractionException ex) {
            throw new ResponseStatusException(HttpStatus.UNPROCESSABLE_ENTITY,
                    ex.code() + ": " + ex.getMessage());
        }
        if (extraction.sections().isEmpty()) {
            throw new ResponseStatusException(HttpStatus.UNPROCESSABLE_ENTITY,
                    "NO_SECTIONS: The PDF did not contain recognizable chapter or subtopic headings.");
        }

        Path storedFile = safeStoredPath(hash);
        try {
            Files.createDirectories(storageRoot);
            if (!Files.exists(storedFile)) {
                Files.write(storedFile, bytes, StandardOpenOption.CREATE_NEW, StandardOpenOption.WRITE);
            }
        } catch (IOException ex) {
            throw new ResponseStatusException(HttpStatus.INTERNAL_SERVER_ERROR,
                    "The PDF could not be stored outside the web root.", ex);
        }

        long jobId;
        try {
            jobId = insertJob(languageId, technologyId, title, sourceEdition, category, languageVersion,
                    filename, hash, bytes.length, storedFile, extraction, reviewer);
            insertItems(jobId, extraction, languageVersion);
        } catch (DuplicateKeyException ex) {
            Map<String, Object> concurrentDuplicate = findDuplicate(languageId, hash, category);
            if (concurrentDuplicate != null) {
                concurrentDuplicate.put("duplicate", true);
                return concurrentDuplicate;
            }
            throw ex;
        }
        validateInternal(jobId);
        return job(jobId, true);
    }

    @Transactional(readOnly = true)
    public List<Map<String, Object>> list(Long languageId, int limit) {
        int safeLimit = Math.max(1, Math.min(limit, 200));
        if (languageId == null) {
            return jdbc.queryForList("""
                    SELECT j.id,j.language_id AS languageId,l.name AS languageName,l.slug AS languageSlug,
                           j.technology_id AS technologyId,t.name AS technologyName,j.source_title AS sourceTitle,
                           j.source_edition AS sourceEdition,j.content_category AS contentCategory,
                           j.language_version AS languageVersion,j.original_filename AS originalFilename,
                           j.document_sha256 AS documentSha256,j.file_size_bytes AS fileSizeBytes,
                           j.page_count AS pageCount,j.extracted_characters AS extractedCharacters,
                           j.status,j.error_code AS errorCode,j.error_message AS errorMessage,j.created_by AS createdBy,
                           j.created_at AS createdAt,j.updated_at AS updatedAt,j.validated_at AS validatedAt,j.confirmed_at AS confirmedAt,
                           (SELECT COUNT(*) FROM curriculum_import_items i WHERE i.import_job_id=j.id) AS itemCount,
                           (SELECT COUNT(*) FROM curriculum_import_items i WHERE i.import_job_id=j.id AND i.item_type='CHAPTER') AS chapterCount,
                           (SELECT COUNT(*) FROM curriculum_import_items i WHERE i.import_job_id=j.id AND i.item_type='SUBTOPIC') AS subtopicCount
                    FROM curriculum_import_jobs j JOIN languages l ON l.id=j.language_id
                    LEFT JOIN technologies t ON t.id=j.technology_id
                    ORDER BY j.created_at DESC LIMIT ?
                    """, safeLimit);
        }
        ensureLanguage(languageId);
        return jdbc.queryForList("""
                SELECT j.id,j.language_id AS languageId,l.name AS languageName,l.slug AS languageSlug,
                       j.technology_id AS technologyId,t.name AS technologyName,j.source_title AS sourceTitle,
                       j.source_edition AS sourceEdition,j.content_category AS contentCategory,
                       j.language_version AS languageVersion,j.original_filename AS originalFilename,
                       j.document_sha256 AS documentSha256,j.file_size_bytes AS fileSizeBytes,
                       j.page_count AS pageCount,j.extracted_characters AS extractedCharacters,
                       j.status,j.error_code AS errorCode,j.error_message AS errorMessage,j.created_by AS createdBy,
                       j.created_at AS createdAt,j.updated_at AS updatedAt,j.validated_at AS validatedAt,j.confirmed_at AS confirmedAt,
                       (SELECT COUNT(*) FROM curriculum_import_items i WHERE i.import_job_id=j.id) AS itemCount,
                       (SELECT COUNT(*) FROM curriculum_import_items i WHERE i.import_job_id=j.id AND i.item_type='CHAPTER') AS chapterCount,
                       (SELECT COUNT(*) FROM curriculum_import_items i WHERE i.import_job_id=j.id AND i.item_type='SUBTOPIC') AS subtopicCount
                FROM curriculum_import_jobs j JOIN languages l ON l.id=j.language_id
                LEFT JOIN technologies t ON t.id=j.technology_id
                WHERE j.language_id=? ORDER BY j.created_at DESC LIMIT ?
                """, languageId, safeLimit);
    }

    @Transactional(readOnly = true)
    public Map<String, Object> preview(long id) {
        return job(id, true);
    }

    @Transactional
    public Map<String, Object> validate(long id) {
        validateInternal(id);
        return job(id, true);
    }

    @Transactional
    public Map<String, Object> confirm(long id) {
        Map<String, Object> current = jobForUpdate(id);
        String status = string(current.get("status"));
        if ("CONFIRMED".equals(status)) return job(id, true);
        if ("CANCELLED".equals(status)) throw conflict("A cancelled import cannot be confirmed.");
        validateInternal(id);
        current = jobForUpdate(id);
        long languageId = number(current.get("languageId"));
        String sourceTitle = string(current.get("sourceTitle"));
        String edition = string(current.get("sourceEdition"));
        String languageVersion = string(current.get("languageVersion"));
        String sourceReference = "codivara://curriculum-import/" + id;
        List<Map<String, Object>> items = items(id);
        Map<Long, Long> topicIds = new LinkedHashMap<>();
        for (Map<String, Object> item : items) {
            if (!"CHAPTER".equals(string(item.get("itemType")))) continue;
            long topicId = findOrCreateTopic(languageId, null, item, true);
            topicIds.put(number(item.get("id")), topicId);
            updateItem(number(item.get("id")), "IMPORTED", topicId, null, null);
        }

        for (Map<String, Object> item : items) {
            if (!"SUBTOPIC".equals(string(item.get("itemType")))) continue;
            Long parentItemId = nullableNumber(item.get("parentItemId"));
            Long parentTopicId = parentItemId == null ? null : topicIds.get(parentItemId);
            if (parentTopicId == null) {
                updateItem(number(item.get("id")), "CONFLICT", null, null, null);
                continue;
            }
            long topicId = findOrCreateTopic(languageId, parentTopicId, item, false);
            topicIds.put(number(item.get("id")), topicId);
            Long existingContent = existingReferenceId(languageId, string(item.get("slug")));
            if (existingContent != null) {
                updateItem(number(item.get("id")), "EXISTING", topicId, "REFERENCE", existingContent);
                continue;
            }
            long contentId = insertReference(languageId, topicId, item, languageVersion);
            insertSource(contentId, sourceReference, sourceTitle, edition, languageVersion,
                    number(item.get("sourcePageStart")), number(item.get("sourcePageEnd")));
            updateItem(number(item.get("id")), "IMPORTED", topicId, "REFERENCE", contentId);
        }
        jdbc.update("UPDATE curriculum_import_jobs SET status='CONFIRMED',confirmed_at=UTC_TIMESTAMP(6) WHERE id=?", id);
        return job(id, true);
    }

    @Transactional
    public Map<String, Object> cancel(long id) {
        Map<String, Object> current = jobForUpdate(id);
        String status = string(current.get("status"));
        if ("CONFIRMED".equals(status)) throw conflict("A confirmed import cannot be cancelled.");
        if (!"CANCELLED".equals(status))
            jdbc.update("UPDATE curriculum_import_jobs SET status='CANCELLED' WHERE id=?", id);
        return job(id, true);
    }

    private void validateInternal(long id) {
        Map<String, Object> job = jobForUpdate(id);
        String status = string(job.get("status"));
        if ("CONFIRMED".equals(status)) return;
        if ("CANCELLED".equals(status)) throw conflict("A cancelled import cannot be validated.");
        long languageId = number(job.get("languageId"));
        List<Map<String, Object>> items = items(id);
        int conflicts = 0;
        Map<String, Long> chapterIds = new LinkedHashMap<>();
        Map<Long, Boolean> chapterResolves = new LinkedHashMap<>();
        for (Map<String, Object> item : items) {
            if (!"CHAPTER".equals(string(item.get("itemType")))) continue;
            Long topicId = existingTopicId(languageId, null, string(item.get("slug")));
            if (topicId == null) {
                boolean available = existingTopicAnyParent(languageId, string(item.get("slug"))) == null;
                chapterResolves.put(number(item.get("id")), available);
                updateItem(number(item.get("id")), available ? "NEW" : "CONFLICT", null, null, null);
                if (!available) conflicts++;
            } else {
                chapterIds.put(string(item.get("slug")), topicId);
                chapterResolves.put(number(item.get("id")), true);
                updateItem(number(item.get("id")), "EXISTING", topicId, null, null);
            }
        }
        for (Map<String, Object> item : items) {
            if (!"SUBTOPIC".equals(string(item.get("itemType")))) continue;
            Long parentItemId = nullableNumber(item.get("parentItemId"));
            Long parentTopicId = parentItemId == null ? null : topicIdForItem(items, parentItemId, chapterIds);
            Long topicId = parentTopicId == null ? null : existingTopicId(languageId, parentTopicId, string(item.get("slug")));
            Long contentId = existingReferenceId(languageId, string(item.get("slug")));
            boolean parentResolves = parentItemId != null && chapterResolves.getOrDefault(parentItemId, false);
            if (contentId != null || topicId != null) {
                updateItem(number(item.get("id")), "EXISTING", topicId, contentId == null ? null : "REFERENCE", contentId);
            } else if (!parentResolves || existingTopicAnyParent(languageId, string(item.get("slug"))) != null) {
                updateItem(number(item.get("id")), "CONFLICT", null, null, null);
                conflicts++;
            } else {
                updateItem(number(item.get("id")), "NEW", null, null, null);
            }
        }
        if (conflicts > 0) throw conflict("The import contains subtopics whose chapter could not be resolved.");
        jdbc.update("UPDATE curriculum_import_jobs SET status='VALIDATED',validated_at=UTC_TIMESTAMP(6) WHERE id=?", id);
    }

    private long findOrCreateTopic(long languageId, Long parentId, Map<String, Object> item, boolean chapter) {
        String slug = string(item.get("slug"));
        Long existing = existingTopicId(languageId, parentId, slug);
        if (existing != null) return existing;
        String description = "Imported curriculum outline. Learning content remains subject to source and editorial review.";
        String level = normalizeDifficulty(string(item.get("difficulty")));
        int sortOrder = (int) number(item.get("sourcePageStart"));
        try {
            return insertAndReturnId("""
                    INSERT INTO language_topics(language_id,parent_id,title,slug,description,learning_level,sort_order,status)
                    VALUES(?,?,?,?,?,?,?,'PUBLISHED')
                    """, languageId, parentId, string(item.get("title")), slug, description, level, sortOrder);
        } catch (DuplicateKeyException ex) {
            Long concurrent = existingTopicId(languageId, parentId, slug);
            if (concurrent != null) return concurrent;
            throw ex;
        }
    }

    private long insertReference(long languageId, long topicId, Map<String, Object> item, String languageVersion) {
        String code = string(item.get("codeExamples"));
        String output = string(item.get("expectedOutput"));
        String content = buildMarkdown(item);
        String summary = "Draft extracted from pages " + item.get("sourcePageStart") + "-" + item.get("sourcePageEnd")
                + ". Editorial enrichment and source review are required before publication.";
        return insertAndReturnId("""
                INSERT INTO language_reference_articles(language_id,topic_id,title,slug,summary,content_markdown,
                code_language,language_version,code_example,expected_output,explanation,common_mistakes,
                best_practices,official_source_url,review_status,code_verification_status,status,code_sha256)
                VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,NULL,'DRAFT',?,?,?)
                """, languageId, topicId, string(item.get("title")), string(item.get("slug")), summary, content,
                null, languageVersion, blankToNull(code), blankToNull(output), string(item.get("content")), null,
                null, code.isBlank() ? "NOT_APPLICABLE" : "PENDING", "DRAFT", code.isBlank() ? null : sha256(code));
    }

    private void insertSource(long contentId, String sourceReference, String sourceTitle, String edition,
                              String languageVersion, long pageStart, long pageEnd) {
        String section = "PDF pages " + pageStart + "-" + pageEnd;
        jdbc.update("""
                INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,
                accessed_on,notes,source_section_hint,source_version,licence_notes)
                VALUES('REFERENCE',?,?,?,?,?,?,?,?,?)
                """, contentId, sourceTitle, sourceReference, "UPLOADED_PDF", LocalDate.now(ZoneOffset.UTC),
                "Stored outside the web root; SHA-256 and import metadata are recorded on the import job.", section,
                blankToNull(languageVersion == null || languageVersion.isBlank() ? edition : languageVersion),
                "Administrator must confirm attribution and licence before publication.");
    }

    private String buildMarkdown(Map<String, Object> item) {
        String sourceText = string(item.get("content"));
        StringBuilder markdown = new StringBuilder();
        markdown.append("# ").append(string(item.get("title"))).append("\\n\\n");
        markdown.append("## Draft learning objectives\\n\\n");
        markdown.append("- Understand the concepts described in this imported source section.\\n");
        markdown.append("- Relate the source examples to the selected programming-language track.\\n\\n");
        markdown.append("## Extracted source material\\n\\n").append(sourceText).append("\\n\\n");
        markdown.append("## Editorial checklist\\n\\n");
        markdown.append("This record was extracted deterministically from the uploaded PDF. An administrator must add or verify the explanation, examples, mistakes, best practices, practice questions and interview questions before publication.");
        return markdown.toString();
    }

    private void insertItems(long jobId, CurriculumPdfExtractor.CurriculumPdfExtraction extraction, String languageVersion) {
        Map<String, Long> itemIds = new LinkedHashMap<>();
        for (CurriculumPdfExtractor.ExtractedSection section : extraction.sections()) {
            Long parentId = section.parentSlug() == null ? null : itemIds.get("CHAPTER:" + section.parentSlug());
            long itemId = insertAndReturnId("""
                    INSERT INTO curriculum_import_items(import_job_id,parent_item_id,item_type,title,slug,identity_key,
                    summary,learning_objectives,content_markdown,syntax_rules,code_examples,expected_output,
                    detailed_explanation,real_world_applications,common_mistakes,best_practices,practice_questions,
                    interview_questions,difficulty,language_version,source_page_start,source_page_end,source_section,duplicate_status)
                    VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,'NEW')
                    """, jobId, parentId, section.itemType(), section.title(), section.slug(), section.identityKey(),
                    "Extracted PDF section; editorial enrichment required.",
                    "Understand and review the concepts presented in this source section.", section.content(), null,
                    blankToNull(section.codeExamples()), blankToNull(section.expectedOutput()), section.content(), null,
                    null, null, null, null, normalizeDifficulty(null), languageVersion, section.sourcePageStart(),
                    section.sourcePageEnd(), "PDF pages " + section.sourcePageStart() + "-" + section.sourcePageEnd());
            itemIds.put(section.itemType() + ":" + section.slug(), itemId);
        }
        // Reconnect subtopics to their chapter rows after both item types exist.
        for (CurriculumPdfExtractor.ExtractedSection section : extraction.sections()) {
            if ("SUBTOPIC".equals(section.itemType())) {
                Long childId = itemIds.get("SUBTOPIC:" + section.slug());
                Long parentId = itemIds.get("CHAPTER:" + section.parentSlug());
                jdbc.update("UPDATE curriculum_import_items SET parent_item_id=? WHERE id=?", parentId, childId);
            }
        }
    }

    private Map<String, Object> job(long id, boolean includeItems) {
        Map<String, Object> result = new LinkedHashMap<>(jobRow(id));
        if (includeItems) result.put("items", items(id));
        return result;
    }

    private Map<String, Object> jobForUpdate(long id) {
        return jobRow(id, true);
    }

    private Map<String, Object> jobRow(long id) { return jobRow(id, false); }

    private Map<String, Object> jobRow(long id, boolean forUpdate) {
        String lock = forUpdate ? " FOR UPDATE" : "";
        try {
            return jdbc.queryForMap("""
                    SELECT j.id,j.language_id AS languageId,l.name AS languageName,l.slug AS languageSlug,
                           j.technology_id AS technologyId,t.name AS technologyName,j.source_title AS sourceTitle,
                           j.source_edition AS sourceEdition,j.content_category AS contentCategory,
                           j.language_version AS languageVersion,j.original_filename AS originalFilename,
                           j.document_sha256 AS documentSha256,j.file_size_bytes AS fileSizeBytes,
                           j.page_count AS pageCount,j.extracted_characters AS extractedCharacters,
                           j.status,j.error_code AS errorCode,j.error_message AS errorMessage,j.created_by AS createdBy,
                           j.created_at AS createdAt,j.updated_at AS updatedAt,j.validated_at AS validatedAt,j.confirmed_at AS confirmedAt
                    FROM curriculum_import_jobs j JOIN languages l ON l.id=j.language_id
                    LEFT JOIN technologies t ON t.id=j.technology_id WHERE j.id=?
                    """ + lock, id);
        } catch (org.springframework.dao.EmptyResultDataAccessException ex) {
            throw new ResponseStatusException(HttpStatus.NOT_FOUND, "Curriculum import was not found.");
        }
    }

    private List<Map<String, Object>> items(long jobId) {
        return jdbc.queryForList("""
                SELECT i.id,i.import_job_id AS importJobId,i.parent_item_id AS parentItemId,i.item_type AS itemType,
                       i.title,i.slug,i.identity_key AS identityKey,i.summary,i.learning_objectives AS learningObjectives,
                       i.content_markdown AS contentMarkdown,i.syntax_rules AS syntaxRules,i.code_examples AS codeExamples,
                       i.expected_output AS expectedOutput,i.detailed_explanation AS detailedExplanation,
                       i.real_world_applications AS realWorldApplications,i.common_mistakes AS commonMistakes,
                       i.best_practices AS bestPractices,i.practice_questions AS practiceQuestions,
                       i.interview_questions AS interviewQuestions,i.difficulty,i.language_version AS languageVersion,
                       i.source_page_start AS sourcePageStart,i.source_page_end AS sourcePageEnd,i.source_section AS sourceSection,
                       i.duplicate_status AS duplicateStatus,i.target_topic_id AS targetTopicId,
                       i.target_content_type AS targetContentType,i.target_content_id AS targetContentId
                FROM curriculum_import_items i WHERE i.import_job_id=?
                ORDER BY i.source_page_start,i.item_type='CHAPTER' DESC,i.id
                """, jobId);
    }

    private void updateItem(long id, String status, Long topicId, String contentType, Long contentId) {
        jdbc.update("UPDATE curriculum_import_items SET duplicate_status=?,target_topic_id=?,target_content_type=?,target_content_id=? WHERE id=?",
                status, topicId, contentType, contentId, id);
    }

    private Map<String, Object> findDuplicate(long languageId, String hash, String category) {
        List<Map<String, Object>> rows = jdbc.queryForList("""
                SELECT j.id,j.language_id AS languageId,l.name AS languageName,l.slug AS languageSlug,
                       j.technology_id AS technologyId,j.source_title AS sourceTitle,j.source_edition AS sourceEdition,
                       j.content_category AS contentCategory,j.language_version AS languageVersion,
                       j.original_filename AS originalFilename,j.document_sha256 AS documentSha256,
                       j.file_size_bytes AS fileSizeBytes,j.page_count AS pageCount,j.extracted_characters AS extractedCharacters,
                       j.status,j.error_code AS errorCode,j.error_message AS errorMessage,j.created_by AS createdBy,
                       j.created_at AS createdAt,j.updated_at AS updatedAt,j.validated_at AS validatedAt,j.confirmed_at AS confirmedAt,
                       (SELECT COUNT(*) FROM curriculum_import_items i WHERE i.import_job_id=j.id) AS itemCount,
                       (SELECT COUNT(*) FROM curriculum_import_items i WHERE i.import_job_id=j.id AND i.item_type='CHAPTER') AS chapterCount,
                       (SELECT COUNT(*) FROM curriculum_import_items i WHERE i.import_job_id=j.id AND i.item_type='SUBTOPIC') AS subtopicCount
                FROM curriculum_import_jobs j JOIN languages l ON l.id=j.language_id
                WHERE j.language_id=? AND j.document_sha256=? AND j.content_category=?
                """, languageId, hash, category);
        return rows.isEmpty() ? null : new LinkedHashMap<>(rows.getFirst());
    }

    private Long existingTopicId(long languageId, Long parentId, String slug) {
        List<Long> rows = parentId == null
                ? jdbc.query("SELECT id FROM language_topics WHERE language_id=? AND slug=? AND parent_id IS NULL", (rs, n) -> rs.getLong(1), languageId, slug)
                : jdbc.query("SELECT id FROM language_topics WHERE language_id=? AND slug=? AND parent_id=?", (rs, n) -> rs.getLong(1), languageId, slug, parentId);
        return rows.isEmpty() ? null : rows.getFirst();
    }

    private Long existingTopicAnyParent(long languageId, String slug) {
        List<Long> rows = jdbc.query("SELECT id FROM language_topics WHERE language_id=? AND slug=?", (rs, n) -> rs.getLong(1), languageId, slug);
        return rows.isEmpty() ? null : rows.getFirst();
    }

    private Long existingReferenceId(long languageId, String slug) {
        List<Long> rows = jdbc.query("SELECT id FROM language_reference_articles WHERE language_id=? AND slug=?", (rs, n) -> rs.getLong(1), languageId, slug);
        return rows.isEmpty() ? null : rows.getFirst();
    }

    private Long topicIdForItem(List<Map<String, Object>> items, long itemId, Map<String, Long> chapterIds) {
        for (Map<String, Object> item : items) {
            if (number(item.get("id")) == itemId) {
                String slug = string(item.get("slug"));
                return chapterIds.get(slug);
            }
        }
        return null;
    }

    private long insertJob(long languageId, Long technologyId, String sourceTitle, String sourceEdition,
                           String category, String languageVersion, String filename, String hash, long size,
                           Path storedFile, CurriculumPdfExtractor.CurriculumPdfExtraction extraction, String reviewer) {
        return insertAndReturnId("""
                INSERT INTO curriculum_import_jobs(language_id,technology_id,source_title,source_edition,content_category,
                language_version,original_filename,document_sha256,file_size_bytes,stored_file_path,page_count,
                extracted_characters,status,created_by)
                VALUES(?,?,?,?,?,?,?,?,?,?,?,?,'EXTRACTED',?)
                """, languageId, technologyId, sourceTitle, blankToNull(sourceEdition), category,
                blankToNull(languageVersion), filename, hash, size, storedFile.toString(), extraction.pageCount(),
                extraction.extractedCharacters(), requiredText(reviewer, "reviewer"));
    }

    private long insertAndReturnId(String sql, Object... args) {
        KeyHolder holder = new GeneratedKeyHolder();
        jdbc.update(connection -> {
            PreparedStatement statement = connection.prepareStatement(sql, Statement.RETURN_GENERATED_KEYS);
            for (int i = 0; i < args.length; i++) statement.setObject(i + 1, args[i]);
            return statement;
        }, holder);
        Number key = holder.getKey();
        if (key == null) throw new IllegalStateException("The curriculum import record could not be created.");
        return key.longValue();
    }

    private void ensureLanguage(long languageId) {
        Integer count = jdbc.queryForObject("SELECT COUNT(*) FROM languages WHERE id=? AND active=TRUE", Integer.class, languageId);
        if (count == null || count != 1) throw badRequest("The selected language is not available.");
    }

    private void ensureTechnology(long languageId, Long technologyId) {
        if (technologyId == null) return;
        Integer count = jdbc.queryForObject("SELECT COUNT(*) FROM technologies WHERE id=? AND language_id=? AND active=TRUE", Integer.class, technologyId, languageId);
        if (count == null || count != 1) throw badRequest("The selected technology does not belong to the selected language.");
    }

    private Path safeStoredPath(String hash) {
        Path candidate = storageRoot.resolve(hash + ".pdf").normalize();
        if (!candidate.startsWith(storageRoot)) throw new IllegalStateException("Unsafe curriculum storage path.");
        return candidate;
    }

    private String normalizeCategory(String value) {
        String category = value == null || value.isBlank() ? "LANGUAGE_REFERENCE" : value.trim().toUpperCase(Locale.ROOT);
        if (!CONTENT_CATEGORIES.contains(category)) throw badRequest("contentCategory must be LANGUAGE_REFERENCE, TUTORIAL or INTERVIEW.");
        return category;
    }

    private String normalizeDifficulty(String value) {
        String difficulty = value == null || value.isBlank() ? "BEGINNER" : value.trim().toUpperCase(Locale.ROOT);
        return DIFFICULTIES.contains(difficulty) ? difficulty : "BEGINNER";
    }

    private String requiredText(String value, String field) {
        if (value == null || value.isBlank()) throw badRequest(field + " is required.");
        return value.trim();
    }

    private String blankToNull(String value) { return value == null || value.isBlank() ? null : value; }
    private String string(Object value) { return value == null ? "" : String.valueOf(value); }
    private long number(Object value) { return value == null ? 0L : ((Number) value).longValue(); }
    private Long nullableNumber(Object value) { return value == null ? null : ((Number) value).longValue(); }

    private String sha256(byte[] bytes) {
        try {
            return HexFormat.of().formatHex(MessageDigest.getInstance("SHA-256").digest(bytes));
        } catch (NoSuchAlgorithmException ex) {
            throw new IllegalStateException("SHA-256 is unavailable.", ex);
        }
    }

    private String sha256(String value) {
        return sha256(value.getBytes(java.nio.charset.StandardCharsets.UTF_8));
    }

    private ResponseStatusException badRequest(String message) { return new ResponseStatusException(HttpStatus.BAD_REQUEST, message); }
    private ResponseStatusException conflict(String message) { return new ResponseStatusException(HttpStatus.CONFLICT, message); }
}
