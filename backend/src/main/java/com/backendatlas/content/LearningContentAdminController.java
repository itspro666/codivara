package com.backendatlas.content;

import jakarta.validation.Valid;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import org.springframework.http.HttpStatus;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.server.ResponseStatusException;
import org.springframework.security.core.Authentication;
import org.springframework.security.core.context.SecurityContextHolder;

import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.sql.Timestamp;
import java.time.Instant;
import java.util.HexFormat;
import java.util.List;
import java.util.Map;

@RestController
@Transactional
@RequestMapping("/api/admin/learning-content")
public class LearningContentAdminController {
    private final JdbcTemplate jdbc;

    public LearningContentAdminController(JdbcTemplate jdbc) {
        this.jdbc = jdbc;
    }

    public record ReferenceRequest(@NotNull Long languageId, @NotNull Long topicId,
        @NotBlank String title, @NotBlank String slug, String summary,
        @NotBlank String contentMarkdown, String codeLanguage, String languageVersion,
        String codeExample, String expectedOutput, String explanation,
        String commonMistakes, String bestPractices, String officialSourceUrl, String sourceKind,
        String sourceSectionHint, String sourceVersion, String licenceNotes,
        String reviewStatus, String codeVerificationStatus, String status) {}

    public record TutorialRequest(@NotNull Long languageId, Long topicId,
        @NotBlank String title, @NotBlank String slug, String summary, String difficulty,
        Integer estimatedMinutes, String prerequisites, @NotBlank String contentMarkdown,
        String codeLanguage, String languageVersion, String codeExample,
        String expectedOutput, String walkthrough, String projectExercise,
        String officialSourceUrl, String sourceKind, String sourceSectionHint, String sourceVersion,
        String licenceNotes, String reviewStatus, String codeVerificationStatus, String status) {}

    public record InterviewRequest(@NotNull Long languageId, Long topicId,
        @NotBlank String title, @NotBlank String slug, @NotBlank String questionText,
        @NotBlank String shortAnswer, @NotBlank String detailedAnswer, String difficulty,
        String experienceLevel, String codeLanguage, String languageVersion, String codeExample, String expectedOutput,
        String followUpQuestions, String interviewerIntent, String officialSourceUrl, String sourceKind,
        String sourceSectionHint, String sourceVersion, String licenceNotes,
        String reviewStatus, String codeVerificationStatus, String status) {}

    public record CodeVerificationRequest(
        @NotBlank String contentType,
        @NotNull Long contentId,
        @NotBlank String codeSha256,
        String expectedOutputSha256,
        @NotBlank String toolchainName,
        @NotBlank String toolchainVersion,
        @NotBlank String executionCommand,
        String standardOutput,
        String standardError,
        Integer exitCode,
        @NotBlank String executionStatus,
        String environmentLabel,
        @NotNull Instant executedAt,
        String reviewerNotes, String observedResult) {}

    public record PublishRequest(@NotBlank String contentType, @NotNull Long contentId) {}
    public record ReviewRequest(@NotBlank String contentType, @NotNull Long contentId,
        @NotBlank String reviewStatus, String reviewNotes) {}
    public record SourceReviewRequest(@NotBlank String contentType, @NotNull Long contentId,
        @NotBlank String sourceRecordUrl, @NotBlank String sourceUrl, @NotBlank String exactSection,
        @NotBlank String sourceVersion, @NotBlank String reviewNotes) {}

    @PostMapping("/reference")
    public Map<String,Object> createReference(@Valid @RequestBody ReferenceRequest r) {
        validateTopic(r.languageId(), r.topicId());
        String state = status(r.status());
        validateCreation(state, r.reviewStatus());
        String codeHash = hashOrNull(r.codeExample());
        long id = insert("""
            INSERT INTO language_reference_articles(language_id,topic_id,title,slug,summary,content_markdown,
            code_language,language_version,code_example,expected_output,explanation,common_mistakes,
            best_practices,official_source_url,review_status,code_verification_status,status,code_sha256)
            VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
            """, r.languageId(),r.topicId(),r.title().trim(),slug(r.slug()),r.summary(),r.contentMarkdown(),
            r.codeLanguage(),r.languageVersion(),r.codeExample(),r.expectedOutput(),r.explanation(),
            r.commonMistakes(),r.bestPractices(),safeUrl(r.officialSourceUrl()),reviewStatus(r.reviewStatus()),
            verificationStatus(r.codeVerificationStatus(),r.codeExample()),state,codeHash);
        saveSource("REFERENCE", id, r.title(), r.officialSourceUrl(), r.sourceKind(),
            r.sourceSectionHint(), r.sourceVersion(), r.licenceNotes());
        return Map.of("id",id,"contentType","REFERENCE","status",state);
    }

    @PostMapping("/tutorials")
    public Map<String,Object> createTutorial(@Valid @RequestBody TutorialRequest r) {
        if (r.topicId()!=null) validateTopic(r.languageId(),r.topicId());
        String state = status(r.status());
        validateCreation(state, r.reviewStatus());
        String codeHash = hashOrNull(r.codeExample());
        long id = insert("""
            INSERT INTO tutorials(language_id,topic_id,title,slug,summary,difficulty,estimated_minutes,
            prerequisites,content_markdown,code_language,language_version,code_example,expected_output,
            walkthrough,project_exercise,official_source_url,review_status,code_verification_status,status,code_sha256)
            VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
            """, r.languageId(),r.topicId(),r.title().trim(),slug(r.slug()),r.summary(),level(r.difficulty()),
            r.estimatedMinutes()==null?20:r.estimatedMinutes(),r.prerequisites(),r.contentMarkdown(),
            r.codeLanguage(),r.languageVersion(),r.codeExample(),r.expectedOutput(),r.walkthrough(),
            r.projectExercise(),safeUrl(r.officialSourceUrl()),reviewStatus(r.reviewStatus()),
            verificationStatus(r.codeVerificationStatus(),r.codeExample()),state,codeHash);
        saveSource("TUTORIAL", id, r.title(), r.officialSourceUrl(), r.sourceKind(),
            r.sourceSectionHint(), r.sourceVersion(), r.licenceNotes());
        return Map.of("id",id,"contentType","TUTORIAL","status",state);
    }

    @PostMapping("/interviews")
    public Map<String,Object> createInterview(@Valid @RequestBody InterviewRequest r) {
        if (r.topicId()!=null) validateTopic(r.languageId(),r.topicId());
        String state = status(r.status());
        validateCreation(state, r.reviewStatus());
        String codeHash = hashOrNull(r.codeExample());
        long id = insert("""
            INSERT INTO interview_questions(language_id,topic_id,title,slug,question_text,short_answer,
            detailed_answer,difficulty,experience_level,code_language,language_version,code_example,expected_output,
            follow_up_questions,interviewer_intent,official_source_url,review_status,code_verification_status,status,code_sha256)
            VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
            """, r.languageId(),r.topicId(),r.title().trim(),slug(r.slug()),r.questionText(),r.shortAnswer(),
            r.detailedAnswer(),level(r.difficulty()),r.experienceLevel()==null?"FRESHER":r.experienceLevel().toUpperCase(),
            r.codeLanguage(),r.languageVersion(),r.codeExample(),r.expectedOutput(),r.followUpQuestions(),r.interviewerIntent(),
            safeUrl(r.officialSourceUrl()),reviewStatus(r.reviewStatus()),verificationStatus(r.codeVerificationStatus(),r.codeExample()),state,codeHash);
        saveSource("INTERVIEW", id, r.title(), r.officialSourceUrl(), r.sourceKind(),
            r.sourceSectionHint(), r.sourceVersion(), r.licenceNotes());
        return Map.of("id",id,"contentType","INTERVIEW_QUESTION","status",state);
    }

    /**
     * Records a human-observed execution for the exact current code hash.
     * This API can only write MANUAL_ATTESTED evidence. It never creates a trusted runner result.
     */
    @PostMapping("/verification")
    public Map<String,Object> recordVerification(@Valid @RequestBody CodeVerificationRequest r) {
        String type = contentType(r.contentType());
        String table = tableFor(type);
        Map<String,Object> content;
        try {
            content = jdbc.queryForMap("SELECT code_example AS codeExample, code_sha256 AS codeSha256, expected_output AS expectedOutput FROM " + table + " WHERE id=? FOR UPDATE", r.contentId());
        } catch (org.springframework.dao.EmptyResultDataAccessException ex) {
            throw new ResponseStatusException(HttpStatus.NOT_FOUND, "Learning content record was not found.");
        }
        String code = (String) content.get("codeExample");
        String storedHash = (String) content.get("codeSha256");
        String expectedOutput = (String) content.get("expectedOutput");
        if (code == null || code.isBlank()) throw new ResponseStatusException(HttpStatus.CONFLICT, "This content record has no code example to attest.");
        String actualHash = sha256(code);
        if (storedHash == null || !storedHash.equalsIgnoreCase(actualHash) || !storedHash.equalsIgnoreCase(r.codeSha256()))
            throw new ResponseStatusException(HttpStatus.CONFLICT, "The submitted code hash does not match the current saved code. Re-run the current version.");

        String observedOutputHash=sha256(r.standardOutput()==null?"":r.standardOutput());
        if (expectedOutput!=null && !expectedOutput.isEmpty()) {
            if (r.expectedOutputSha256()==null || !r.expectedOutputSha256().equalsIgnoreCase(sha256(expectedOutput)))
                throw new ResponseStatusException(HttpStatus.CONFLICT, "The expected-output hash does not match the saved expected output.");
            if (!expectedOutput.equals(r.standardOutput()==null?"":r.standardOutput()))
                throw new ResponseStatusException(HttpStatus.CONFLICT, "Observed stdout does not exactly match the saved expected output.");
        } else if (r.expectedOutputSha256()!=null) {
            throw new IllegalArgumentException("Do not provide expectedOutputSha256 when the saved content has no expected output.");
        }

        String submittedStatus = r.executionStatus().trim().toUpperCase();
        if (!"MANUAL_ATTESTED".equals(submittedStatus))
            throw new IllegalArgumentException("This endpoint records MANUAL_ATTESTED observations only. Automated PASSED evidence can only be written by the trusted code-runner integration.");
        String observedResult = r.observedResult()==null || r.observedResult().isBlank()
                ? "UNKNOWN" : r.observedResult().trim().toUpperCase();
        if (!List.of("PASSED", "FAILED", "COMPILE_ERROR", "TIMED_OUT", "UNKNOWN").contains(observedResult))
            throw new IllegalArgumentException("observedResult must be PASSED, FAILED, COMPILE_ERROR, TIMED_OUT or UNKNOWN.");
        if ("PASSED".equals(observedResult) && (r.exitCode()==null || r.exitCode()!=0))
            throw new IllegalArgumentException("A manually observed PASSED result must report exit code 0.");
        if (r.codeSha256().length()!=64 || !r.codeSha256().matches("(?i)[0-9a-f]{64}"))
            throw new IllegalArgumentException("codeSha256 must be a 64-character SHA-256 hex digest.");
        if (r.expectedOutputSha256()!=null && !r.expectedOutputSha256().matches("(?i)[0-9a-f]{64}"))
            throw new IllegalArgumentException("expectedOutputSha256 must be a 64-character SHA-256 hex digest.");

        jdbc.update("""
            INSERT INTO learning_code_verifications(content_type,content_id,code_sha256,expected_output_sha256,observed_output_sha256,
            toolchain_name,toolchain_version,execution_command,standard_output,standard_error,exit_code,
            execution_status,environment_label,executed_at,reviewer_label,reviewer_notes,evidence_origin,runner_id,observed_result)
            VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?, 'MANUAL_ATTESTED', NULL, ?)
            """, type, r.contentId(), actualHash, r.expectedOutputSha256(), observedOutputHash, r.toolchainName(), r.toolchainVersion(),
            r.executionCommand(), r.standardOutput(), r.standardError(), r.exitCode(), "MANUAL_ATTESTED",
            r.environmentLabel(), Timestamp.from(r.executedAt()), currentReviewer(), r.reviewerNotes(), observedResult);

        jdbc.update("UPDATE " + table + " SET code_verification_status='MANUAL_ATTESTED' WHERE id=? AND code_sha256=?", r.contentId(), actualHash);
        return Map.of("contentType",type,"contentId",r.contentId(),"codeSha256",actualHash,
                "codeVerificationStatus","MANUAL_ATTESTED","evidenceOrigin","MANUAL_ATTESTED","observedResult",observedResult);
    }

    /**
     * Confirms that the exact primary-source page and section were opened and checked.
     * The source root URL and a topic-title hint are not enough to pass this gate.
     */
    @PostMapping("/source-review")
    public Map<String,Object> reviewSource(@Valid @RequestBody SourceReviewRequest r) {
        String type = contentType(r.contentType());
        String table = tableFor(type);
        String recordUrl = reviewableSourceReference(r.sourceRecordUrl());
        String exactUrl = reviewableSourceReference(r.sourceUrl());
        if (recordUrl.length() > 1000 || exactUrl.length() > 500)
            throw new IllegalArgumentException("The reviewed source URL must be 500 characters or fewer.");
        if (isUploadedSource(exactUrl)) {
            Integer uploadedSource = jdbc.queryForObject("SELECT COUNT(*) FROM learning_content_sources WHERE content_type=? AND content_id=? AND source_url=? AND source_kind='UPLOADED_PDF'", Integer.class, type, r.contentId(), exactUrl);
            if (uploadedSource == null || uploadedSource != 1)
                throw new ResponseStatusException(HttpStatus.NOT_FOUND, "The uploaded PDF source record was not found for this content item.");
        }
        if (r.exactSection().trim().length() < 5)
            throw new IllegalArgumentException("Provide the exact documentation heading, section, clause or API entry that was checked.");
        if (r.sourceVersion().trim().length() < 2)
            throw new IllegalArgumentException("Provide the exact source edition or version checked.");
        Integer recordExists = jdbc.queryForObject("SELECT COUNT(*) FROM " + table + " WHERE id=?", Integer.class, r.contentId());
        if (recordExists == null || recordExists != 1)
            throw new ResponseStatusException(HttpStatus.NOT_FOUND, "Learning content record was not found.");
        int changed = jdbc.update("""
            UPDATE learning_content_sources
            SET source_url=?,source_section_hint=?,source_version=?,source_review_status='VERIFIED',
                source_reviewed_by=?,source_reviewed_at=UTC_TIMESTAMP(6),source_review_notes=?
            WHERE content_type=? AND content_id=? AND source_url=?
            """, exactUrl, r.exactSection().trim(), r.sourceVersion().trim(), currentReviewer(),
            r.reviewNotes().trim(), type, r.contentId(), recordUrl);
        if (changed == 0) throw new ResponseStatusException(HttpStatus.NOT_FOUND, "Source record was not found for this content item.");
        jdbc.update("UPDATE " + table + " SET official_source_url=? WHERE id=?", exactUrl, r.contentId());
        return Map.of("contentType",type,"contentId",r.contentId(),"sourceReviewStatus","VERIFIED","sourceUrl",exactUrl);
    }

    /** Publishes only after editorial review, a source URL and (when code exists) matching passing evidence. */
    @PostMapping("/publish")
    public Map<String,Object> publish(@Valid @RequestBody PublishRequest r) {
        String type = contentType(r.contentType());
        String table = tableFor(type);
        Map<String,Object> content;
        try {
            content = jdbc.queryForMap("""
                SELECT code_example AS codeExample, code_sha256 AS codeSha256,
                       official_source_url AS sourceUrl, language_version AS languageVersion,
                       review_status AS reviewStatus, code_verification_status AS codeVerificationStatus
                FROM
                """ + table + " WHERE id=? FOR UPDATE", r.contentId());
        } catch (org.springframework.dao.EmptyResultDataAccessException ex) {
            throw new ResponseStatusException(HttpStatus.NOT_FOUND, "Learning content record was not found.");
        }
        if (!"VERIFIED".equalsIgnoreCase((String) content.get("reviewStatus")))
            throw new ResponseStatusException(HttpStatus.CONFLICT, "Editorial review must be VERIFIED before publication.");
        String sourceUrl=(String) content.get("sourceUrl");
        if (sourceUrl==null || (!sourceUrl.startsWith("https://") && !isUploadedSource(sourceUrl)))
            throw new ResponseStatusException(HttpStatus.CONFLICT, "A verified HTTPS or uploaded-PDF source is required before publication.");
        Integer sourceCount=jdbc.queryForObject("""
            SELECT COUNT(*) FROM learning_content_sources
            WHERE content_type=? AND content_id=? AND source_url=?
              AND source_review_status='VERIFIED'
              AND source_section_hint IS NOT NULL AND source_section_hint<>''
              AND source_version IS NOT NULL AND source_version<>''
              AND source_reviewed_by IS NOT NULL AND source_reviewed_at IS NOT NULL
            """,Integer.class,type,r.contentId(),sourceUrl);
        if (sourceCount==null || sourceCount==0)
            throw new ResponseStatusException(HttpStatus.CONFLICT, "Verify the exact primary-source page, section/clause and version before publication.");
        String code=(String) content.get("codeExample");
        if (code!=null && !code.isBlank()) {
            String currentHash=sha256(code);
            String storedHash=(String) content.get("codeSha256");
            if (storedHash==null || !storedHash.equalsIgnoreCase(currentHash))
                throw new ResponseStatusException(HttpStatus.CONFLICT, "Code changed after verification; verify the current code again.");
            if (!"VERIFIED".equalsIgnoreCase((String) content.get("codeVerificationStatus")))
                throw new ResponseStatusException(HttpStatus.CONFLICT, "A passing result from the trusted code runner for the current code is required before publication. MANUAL_ATTESTED observations are not sufficient.");
            Integer passing = jdbc.queryForObject("""
                SELECT COUNT(*) FROM learning_code_verifications
                WHERE content_type=? AND content_id=? AND code_sha256=? AND execution_status='PASSED' AND exit_code=0
                  AND evidence_origin='TRUSTED_RUNNER' AND runner_id IS NOT NULL AND runner_id<>''
                """, Integer.class, type, r.contentId(), currentHash);
            if (passing==null || passing==0)
                throw new ResponseStatusException(HttpStatus.CONFLICT, "A passing result from the trusted code runner for the current code is required before publication. MANUAL_ATTESTED observations are not sufficient.");
            if (content.get("languageVersion")==null || ((String)content.get("languageVersion")).isBlank())
                throw new ResponseStatusException(HttpStatus.CONFLICT, "Specify the compiler, runtime or SQL dialect version before publishing code.");
        }
        jdbc.update("UPDATE " + table + " SET status='PUBLISHED' WHERE id=?", r.contentId());
        return Map.of("contentType",type,"contentId",r.contentId(),"status","PUBLISHED");
    }

    @PostMapping("/review")
    public Map<String,Object> review(@Valid @RequestBody ReviewRequest r) {
        String type=contentType(r.contentType());
        String next=reviewStatus(r.reviewStatus());
        if (!List.of("IN_REVIEW","VERIFIED").contains(next))
            throw new IllegalArgumentException("Review status must be IN_REVIEW or VERIFIED.");
        String table=tableFor(type);
        if (next.equals("VERIFIED")) {
            Integer verifiedSource = jdbc.queryForObject("SELECT COUNT(*) FROM learning_content_sources WHERE content_type=? AND content_id=? AND source_review_status='VERIFIED' AND source_reviewed_by IS NOT NULL AND source_reviewed_at IS NOT NULL", Integer.class, type, r.contentId());
            if (verifiedSource == null || verifiedSource == 0)
                throw new ResponseStatusException(HttpStatus.CONFLICT, "Verify the exact primary source before completing editorial review.");
        }
        int changed=jdbc.update("UPDATE " + table + " SET review_status=?,reviewed_by=?,reviewed_at=UTC_TIMESTAMP(6),review_notes=? WHERE id=?",
            next,currentReviewer(),r.reviewNotes(),r.contentId());
        if (changed!=1) throw new ResponseStatusException(HttpStatus.NOT_FOUND,"Learning content record was not found.");
        return Map.of("contentType",type,"contentId",r.contentId(),"reviewStatus",next);
    }

    @GetMapping("/drafts")
    public List<Map<String,Object>> drafts(@RequestParam(required=false) String contentType,
                                           @RequestParam(defaultValue="500") int limit) {
        int safeLimit=Math.max(1,Math.min(limit,1000));
        String filter=contentType==null||contentType.isBlank()?"":" WHERE contentType=?";
        String sql="""
            SELECT * FROM (
              SELECT 'REFERENCE' AS contentType,r.id,l.name AS languageName,t.title AS topicTitle,r.title,r.slug,r.status,
                     r.review_status AS reviewStatus,r.code_verification_status AS codeVerificationStatus,r.updated_at AS updatedAt,
                     (SELECT s.source_review_status FROM learning_content_sources s WHERE s.content_type='REFERENCE' AND s.content_id=r.id ORDER BY CASE WHEN s.source_kind IN ('LANGUAGE_STANDARD','OFFICIAL_DOCUMENTATION') THEN 0 ELSE 1 END, s.id LIMIT 1) AS sourceReviewStatus,
                     (SELECT s.source_url FROM learning_content_sources s WHERE s.content_type='REFERENCE' AND s.content_id=r.id ORDER BY CASE WHEN s.source_kind IN ('LANGUAGE_STANDARD','OFFICIAL_DOCUMENTATION') THEN 0 ELSE 1 END, s.id LIMIT 1) AS sourceUrl
              FROM language_reference_articles r JOIN languages l ON l.id=r.language_id JOIN language_topics t ON t.id=r.topic_id
              UNION ALL
              SELECT 'TUTORIAL',u.id,l.name,t.title,u.title,u.slug,u.status,u.review_status,u.code_verification_status,u.updated_at,
                     (SELECT s.source_review_status FROM learning_content_sources s WHERE s.content_type='TUTORIAL' AND s.content_id=u.id ORDER BY CASE WHEN s.source_kind IN ('LANGUAGE_STANDARD','OFFICIAL_DOCUMENTATION') THEN 0 ELSE 1 END, s.id LIMIT 1),
                     (SELECT s.source_url FROM learning_content_sources s WHERE s.content_type='TUTORIAL' AND s.content_id=u.id ORDER BY CASE WHEN s.source_kind IN ('LANGUAGE_STANDARD','OFFICIAL_DOCUMENTATION') THEN 0 ELSE 1 END, s.id LIMIT 1)
              FROM tutorials u JOIN languages l ON l.id=u.language_id LEFT JOIN language_topics t ON t.id=u.topic_id
              UNION ALL
              SELECT 'INTERVIEW',q.id,l.name,t.title,q.title,q.slug,q.status,q.review_status,q.code_verification_status,q.updated_at,
                     (SELECT s.source_review_status FROM learning_content_sources s WHERE s.content_type='INTERVIEW' AND s.content_id=q.id ORDER BY CASE WHEN s.source_kind IN ('LANGUAGE_STANDARD','OFFICIAL_DOCUMENTATION') THEN 0 ELSE 1 END, s.id LIMIT 1),
                     (SELECT s.source_url FROM learning_content_sources s WHERE s.content_type='INTERVIEW' AND s.content_id=q.id ORDER BY CASE WHEN s.source_kind IN ('LANGUAGE_STANDARD','OFFICIAL_DOCUMENTATION') THEN 0 ELSE 1 END, s.id LIMIT 1)
              FROM interview_questions q JOIN languages l ON l.id=q.language_id LEFT JOIN language_topics t ON t.id=q.topic_id
            ) content_records
            """ + filter + " ORDER BY updatedAt DESC LIMIT ?";
        if (filter.isEmpty()) return jdbc.queryForList(sql,safeLimit);
        String type=contentType(contentType);
        return jdbc.queryForList(sql,type,safeLimit);
    }

    private String currentReviewer() {
        Authentication authentication = SecurityContextHolder.getContext().getAuthentication();
        if (authentication == null || !authentication.isAuthenticated()
            || authentication.getName() == null || authentication.getName().isBlank()
            || "anonymousUser".equals(authentication.getName())) {
            throw new ResponseStatusException(HttpStatus.UNAUTHORIZED, "An authenticated administrator is required for review evidence.");
        }
        return authentication.getName();
    }

    private void validateTopic(Long languageId, Long topicId) {
        Integer count = jdbc.queryForObject("SELECT COUNT(*) FROM language_topics WHERE id=? AND language_id=?", Integer.class, topicId, languageId);
        if (count == null || count != 1) throw new IllegalArgumentException("The selected topic does not belong to the selected language.");
    }

    private void validateCreation(String state, String review) {
        if (!"DRAFT".equals(state))
            throw new IllegalArgumentException("New learning content must be created as DRAFT. Use the review and publication workflow only after source and code checks.");
        if (review != null && !review.isBlank() && !"DRAFT".equalsIgnoreCase(review.trim()))
            throw new IllegalArgumentException("New content must start with reviewStatus DRAFT. Editorial verification is recorded separately through /review.");
        // Code evidence is never accepted during creation; it must be attached to the exact saved code hash through /verification.
    }

    private long insert(String sql, Object... args) {
        jdbc.update(sql,args);
        Long id = jdbc.queryForObject("SELECT LAST_INSERT_ID()", Long.class);
        if (id == null) throw new IllegalStateException("The content record could not be created.");
        return id;
    }

    private void saveSource(String type, long id, String title, String url, String sourceKind,
                            String sectionHint, String sourceVersion, String licenceNotes) {
        String safe=safeUrl(url);
        if (safe==null) return;
        String kind=sourceKind==null||sourceKind.isBlank()?"OFFICIAL_DOCUMENTATION":sourceKind.trim().toUpperCase();
        if (!List.of("OFFICIAL_DOCUMENTATION","LANGUAGE_STANDARD","AUTHORITATIVE_REFERENCE","OTHER_VERIFIED").contains(kind))
            throw new IllegalArgumentException("Unsupported source kind.");
        jdbc.update("""
            INSERT INTO learning_content_sources(content_type,content_id,source_title,source_url,source_kind,source_section_hint,source_version,licence_notes)
            VALUES(?,?,?,?,?,?,?,?)
            """, type,id,title.trim(),safe,kind,sectionHint,sourceVersion,licenceNotes);
    }

    private String contentType(String value) {
        String result=value==null?"":value.trim().toUpperCase();
        if (!List.of("REFERENCE","TUTORIAL","INTERVIEW").contains(result))
            throw new IllegalArgumentException("contentType must be REFERENCE, TUTORIAL or INTERVIEW.");
        return result;
    }

    private String tableFor(String type) {
        return switch (type) {
            case "REFERENCE" -> "language_reference_articles";
            case "TUTORIAL" -> "tutorials";
            case "INTERVIEW" -> "interview_questions";
            default -> throw new IllegalArgumentException("Unsupported content type.");
        };
    }

    private String hashOrNull(String code) { return code==null||code.isBlank()?null:sha256(code); }

    private String sha256(String value) {
        try {
            byte[] digest=MessageDigest.getInstance("SHA-256").digest(value.getBytes(StandardCharsets.UTF_8));
            return HexFormat.of().formatHex(digest);
        } catch (NoSuchAlgorithmException ex) {
            throw new IllegalStateException("SHA-256 is unavailable.",ex);
        }
    }

    private String safeUrl(String value) {
        if (value == null || value.isBlank()) return null;
        String url = value.trim();
        if (!url.startsWith("https://")) throw new IllegalArgumentException("Source URL must use HTTPS.");
        return url;
    }
    private String reviewableSourceReference(String value) {
        if (value == null || value.isBlank()) throw new IllegalArgumentException("A source reference is required.");
        String url = value.trim();
        if (url.startsWith("https://")) return url;
        if (url.matches("codivara://curriculum-import/[0-9]+")) return url;
        throw new IllegalArgumentException("Source URL must use HTTPS or reference a stored Codivara PDF import.");
    }
    private boolean isUploadedSource(String value) {
        return value != null && value.matches("codivara://curriculum-import/[0-9]+");
    }
    private String slug(String value) {
        String result = value == null ? "" : value.trim().toLowerCase().replaceAll("[^a-z0-9]+", "-").replaceAll("(^-|-$)", "");
        if (result.isBlank()) throw new IllegalArgumentException("A valid URL slug is required.");
        return result;
    }
    private String status(String value) {
        String result = value == null || value.isBlank() ? "DRAFT" : value.trim().toUpperCase();
        if (!result.equals("DRAFT") && !result.equals("PUBLISHED") && !result.equals("ARCHIVED"))
            throw new IllegalArgumentException("Status must be DRAFT, PUBLISHED or ARCHIVED.");
        return result;
    }
    private String reviewStatus(String value) {
        String result = value == null || value.isBlank() ? "DRAFT" : value.trim().toUpperCase();
        if (!result.equals("DRAFT") && !result.equals("IN_REVIEW") && !result.equals("VERIFIED"))
            throw new IllegalArgumentException("Review status must be DRAFT, IN_REVIEW or VERIFIED.");
        return result;
    }
    private String verificationStatus(String value, String code) {
        if (code != null && !code.isBlank()) return "PENDING";
        String result = value == null || value.isBlank() ? "NOT_APPLICABLE" : value.trim().toUpperCase();
        if (!List.of("NOT_APPLICABLE","PENDING","FAILED").contains(result))
            throw new IllegalArgumentException("Code verification status is established only through the execution evidence API.");
        return result;
    }
    private String level(String value) {
        String result = value == null || value.isBlank() ? "BEGINNER" : value.trim().toUpperCase();
        if (!List.of("BEGINNER","INTERMEDIATE","ADVANCED","EXPERT").contains(result))
            throw new IllegalArgumentException("Difficulty must be BEGINNER, INTERMEDIATE, ADVANCED or EXPERT.");
        return result;
    }
}
