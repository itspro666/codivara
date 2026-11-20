package com.backendatlas.dsa;

import com.backendatlas.auth.AppUser;
import com.backendatlas.auth.CurrentUserService;
import com.fasterxml.jackson.core.JsonProcessingException;
import com.fasterxml.jackson.databind.ObjectMapper;
import org.springframework.dao.DuplicateKeyException;
import org.springframework.http.HttpStatus;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.server.ResponseStatusException;

import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.text.Normalizer;
import java.util.ArrayList;
import java.util.HexFormat;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Set;

/**
 * Metadata-only DSA intake. This service never imports problem statements, solutions,
 * tests, or publishes exercises. All candidates require explicit human review.
 */
@Service
public class DsaQuestionBankService {
    private static final Set<String> RIGHTS_STATES = Set.of(
        "PENDING", "LICENSED", "PERMISSIONED", "USER_OWNED", "LINK_ONLY", "RESTRICTED", "UNCLEAR"
    );
    private static final Set<String> REVIEW_DECISIONS = Set.of(
        "CONFIRMED_DUPLICATE", "DISTINCT", "REJECTED"
    );
    private static final Set<String> DIFFICULTIES = Set.of("EASY", "MEDIUM", "HARD");
    private static final int MAX_CANDIDATES = 100;

    private final JdbcTemplate jdbc;
    private final CurrentUserService currentUser;
    private final ObjectMapper mapper;

    public DsaQuestionBankService(JdbcTemplate jdbc, CurrentUserService currentUser, ObjectMapper mapper) {
        this.jdbc = jdbc;
        this.currentUser = currentUser;
        this.mapper = mapper;
    }

    @Transactional
    public Map<String, Object> dryRun(BatchRequest request) {
        AppUser actor = currentUser.requireUser();
        String batchKey = required(request.batchKey(), 120, "batchKey");
        String description = required(request.sourceDescription(), 240, "sourceDescription");
        if (request.candidates() == null || request.candidates().isEmpty() || request.candidates().size() > MAX_CANDIDATES) {
            badRequest("A dry-run batch must contain between 1 and 100 candidate metadata records.");
        }

        List<Map<String, Object>> existing = jdbc.queryForList("""
            SELECT id, batch_status AS batchStatus, input_count AS inputCount,
                   inserted_count AS insertedCount, skipped_count AS skippedCount,
                   duplicate_count AS duplicateCount, rejected_count AS rejectedCount,
                   summary_json AS summaryJson
            FROM dsa_problem_import_batches WHERE batch_key=?
            """, batchKey);
        if (!existing.isEmpty()) {
            Map<String, Object> replay = new LinkedHashMap<>(existing.getFirst());
            replay.put("idempotentReplay", true);
            replay.put("message", "This batch key was already processed. The original result is returned; no records were added.");
            return replay;
        }

        try {
            jdbc.update("""
                INSERT INTO dsa_problem_import_batches
                  (batch_key, source_description, batch_status, input_count, started_by)
                VALUES (?, ?, 'DRY_RUN', ?, ?)
                """, batchKey, description, request.candidates().size(), actor.getId());
        } catch (DuplicateKeyException concurrentReplay) {
            List<Map<String, Object>> replayRows = jdbc.queryForList("""
                SELECT id, batch_status AS batchStatus, input_count AS inputCount,
                       inserted_count AS insertedCount, skipped_count AS skippedCount,
                       duplicate_count AS duplicateCount, rejected_count AS rejectedCount,
                       summary_json AS summaryJson
                FROM dsa_problem_import_batches WHERE batch_key=?
                """, batchKey);
            if (replayRows.isEmpty()) throw concurrentReplay;
            Map<String, Object> replay = new LinkedHashMap<>(replayRows.getFirst());
            replay.put("idempotentReplay", true);
            replay.put("message", "A concurrent request already processed this batch key. The original result is returned.");
            return replay;
        }

        int queued = 0;
        int duplicates = 0;
        int clear = 0;
        List<Map<String, Object>> outcomes = new ArrayList<>();
        Map<String, Long> titleIndex = new java.util.HashMap<>();
        for (Map<String, Object> row : jdbc.queryForList("SELECT id, title FROM dsa_exercises")) {
            String normalized = normalizeTitle(String.valueOf(row.get("title")));
            if (!normalized.isBlank()) titleIndex.putIfAbsent(normalized, ((Number) row.get("id")).longValue());
        }
        for (Candidate candidate : request.candidates()) {
            CandidateData data = validate(candidate);
            Match match = findMatch(data, titleIndex);
            String candidateKey = sha256(String.join("\n",
                data.source(), data.externalId(), data.canonicalUrl(), data.normalizedTitle(),
                data.fingerprint() == null ? "" : data.fingerprint(),
                data.semanticSha256() == null ? "" : data.semanticSha256()));
            Map<String, Object> outcome = new LinkedHashMap<>();
            outcome.put("candidateKey", candidateKey);
            outcome.put("title", data.title());
            outcome.put("matchReason", match.reason());
            outcome.put("matchedExerciseId", match.exerciseId());
            outcome.put("reviewStatus", "PENDING");
            try {
                jdbc.update("""
                    INSERT INTO dsa_problem_duplicate_reviews
                      (batch_key, candidate_key, candidate_title, candidate_source,
                       candidate_external_id, candidate_url, candidate_topic_slug,
                       candidate_difficulty, candidate_fingerprint, candidate_rights_status, candidate_license_name, candidate_license_url,
                       candidate_copyright_holder, candidate_attribution_text, candidate_permission_reference,
                       candidate_algorithmic_intent, candidate_input_output_signature,
                       candidate_constraints_signature, candidate_solution_pattern, candidate_semantic_sha256,
                       matched_exercise_id, match_reason, review_status)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'PENDING')
                    """, batchKey, candidateKey, data.title(), data.source(), data.externalId(),
                    data.canonicalUrl(), data.topicSlug(), data.difficulty(), data.fingerprint(), data.rightsStatus(),
                    data.licenseName(), data.licenseUrl(), data.copyrightHolder(), data.attributionText(),
                    data.permissionReference(), data.algorithmicIntent(), data.inputOutputSignature(),
                    data.constraintsSignature(), data.solutionPattern(), data.semanticSha256(),
                    match.exerciseId(), match.reason());
                queued++;
                if (!"NO_MATCH".equals(match.reason())) duplicates++;
                else clear++;
                outcome.put("queued", true);
            } catch (DuplicateKeyException duplicate) {
                // Stable candidate identity makes retries safe even across different batch keys.
                // A previously queued candidate is counted as skipped for this batch.
                outcome.put("queued", false);
                outcome.put("existingCandidate", true);
            }
            outcomes.add(outcome);
        }

        Map<String, Object> summary = new LinkedHashMap<>();
        summary.put("batchKey", batchKey);
        summary.put("inputCount", request.candidates().size());
        summary.put("queuedCount", queued);
        summary.put("potentialDuplicateCount", duplicates);
        summary.put("noMatchCount", clear);
        summary.put("insertedCount", 0);
        summary.put("publishedCount", 0);
        summary.put("outcomes", outcomes);
        String json;
        try { json = mapper.writeValueAsString(summary); }
        catch (JsonProcessingException ex) { throw new IllegalStateException("Could not serialize intake summary.", ex); }
        jdbc.update("""
            UPDATE dsa_problem_import_batches
            SET batch_status='DRY_RUN', inserted_count=0, skipped_count=?,
                duplicate_count=?, rejected_count=0, summary_json=?, completed_at=CURRENT_TIMESTAMP(6)
            WHERE batch_key=?
            """, request.candidates().size() - queued, duplicates, json, batchKey);
        summary.put("idempotentReplay", false);
        summary.put("batchStatus", "DRY_RUN");
        summary.put("message", "Metadata-only dry run complete. No exercise content was imported or published.");
        return summary;
    }

    public List<Map<String, Object>> reviewQueue(String status, int limit) {
        currentUser.requireUser();
        String normalized = status == null || status.isBlank() ? "PENDING" : status.trim().toUpperCase(Locale.ROOT);
        if (!Set.of("PENDING", "CONFIRMED_DUPLICATE", "DISTINCT", "REJECTED").contains(normalized)) {
            badRequest("Unsupported review status.");
        }
        int boundedLimit = Math.max(1, Math.min(limit, 200));
        return jdbc.queryForList("""
            SELECT r.id, r.batch_key AS batchKey, r.candidate_key AS candidateKey,
                   r.candidate_title AS candidateTitle, r.candidate_source AS candidateSource,
                   r.candidate_external_id AS candidateExternalId, r.candidate_url AS candidateUrl,
                   r.candidate_topic_slug AS candidateTopicSlug,
                   r.candidate_difficulty AS candidateDifficulty,
                   r.candidate_fingerprint AS candidateFingerprint, r.candidate_rights_status AS candidateRightsStatus,
                   r.candidate_license_name AS candidateLicenseName, r.candidate_license_url AS candidateLicenseUrl,
                   r.candidate_copyright_holder AS candidateCopyrightHolder,
                   r.candidate_attribution_text AS candidateAttributionText,
                   r.candidate_permission_reference AS candidatePermissionReference,
                   r.candidate_algorithmic_intent AS candidateAlgorithmicIntent,
                   r.candidate_input_output_signature AS candidateInputOutputSignature,
                   r.candidate_constraints_signature AS candidateConstraintsSignature,
                   r.candidate_solution_pattern AS candidateSolutionPattern,
                   r.candidate_semantic_sha256 AS candidateSemanticSha256,
                   r.matched_exercise_id AS matchedExerciseId, r.match_reason AS matchReason,
                   r.review_status AS reviewStatus, r.review_notes AS reviewNotes,
                   r.reviewed_at AS reviewedAt, r.created_at AS createdAt
            FROM dsa_problem_duplicate_reviews r
            WHERE r.review_status=?
            ORDER BY r.created_at ASC, r.id ASC
            LIMIT ?
            """, normalized, boundedLimit);
    }

    @Transactional
    public void review(long reviewId, ReviewRequest request) {
        AppUser actor = currentUser.requireUser();
        String decision = request.decision() == null ? "" : request.decision().trim().toUpperCase(Locale.ROOT);
        String notes = required(request.reviewNotes(), 2000, "reviewNotes");
        if (!REVIEW_DECISIONS.contains(decision)) badRequest("Unsupported duplicate-review decision.");
        if (notes.length() < 12) badRequest("Review notes must contain at least 12 characters.");
        int changed = jdbc.update("""
            UPDATE dsa_problem_duplicate_reviews
            SET review_status=?, review_notes=?, reviewed_by=?, reviewed_at=CURRENT_TIMESTAMP(6)
            WHERE id=? AND review_status='PENDING'
            """, decision, notes, actor.getId(), reviewId);
        if (changed == 0) {
            Integer exists = jdbc.queryForObject("SELECT COUNT(*) FROM dsa_problem_duplicate_reviews WHERE id=?", Integer.class, reviewId);
            if (exists == null || exists == 0) {
                throw new ResponseStatusException(HttpStatus.NOT_FOUND, "Duplicate-review candidate was not found.");
            }
            throw new ResponseStatusException(HttpStatus.CONFLICT, "This candidate has already been reviewed.");
        }
    }

    @Transactional
    public void registerSourceIdentity(long exerciseId, IdentityRequest request) {
        AppUser reviewer = currentUser.requireUser();
        String source = required(request.sourcePlatform(), 80, "sourcePlatform").toLowerCase(Locale.ROOT);
        String externalId = required(request.externalProblemId(), 180, "externalProblemId");
        String url = optional(request.canonicalUrl(), 1000, "canonicalUrl");
        String rights = required(request.rightsStatus(), 32, "rightsStatus").toUpperCase(Locale.ROOT);
        String license = optional(request.licenseName(), 180, "licenseName");
        String licenseUrl = optional(request.licenseUrl(), 1000, "licenseUrl");
        String holder = optional(request.copyrightHolder(), 240, "copyrightHolder");
        String attribution = optional(request.attributionText(), 10000, "attributionText");
        String permission = optional(request.permissionReference(), 500, "permissionReference");
        String notes = required(request.reviewNotes(), 2000, "reviewNotes");
        if (notes.length() < 12) badRequest("Rights review notes must contain at least 12 characters.");
        if (!RIGHTS_STATES.contains(rights) || "PENDING".equals(rights) || "UNCLEAR".equals(rights) || "RESTRICTED".equals(rights)) {
            badRequest("A source identity can only be registered after rights are cleared as LICENSED, PERMISSIONED, USER_OWNED, or LINK_ONLY.");
        }
        if (!url.isBlank() && !url.startsWith("https://")) badRequest("Canonical source URLs must use HTTPS.");
        if (!licenseUrl.isBlank() && !licenseUrl.startsWith("https://")) badRequest("License URLs must use HTTPS.");
        if ("LICENSED".equals(rights) && (license.isBlank() || licenseUrl.isBlank())) {
            badRequest("LICENSED identities require a license name and HTTPS license URL.");
        }
        if ("PERMISSIONED".equals(rights) && permission.isBlank()) badRequest("PERMISSIONED identities require a permission reference.");
        if ("USER_OWNED".equals(rights) && holder.isBlank() && permission.isBlank()) {
            badRequest("USER_OWNED identities require a copyright holder or ownership reference.");
        }
        Integer exists = jdbc.queryForObject("SELECT COUNT(*) FROM dsa_exercises WHERE id=?", Integer.class, exerciseId);
        if (exists == null || exists == 0) throw new ResponseStatusException(HttpStatus.NOT_FOUND, "DSA exercise was not found.");
        try {
            jdbc.update("""
                INSERT INTO dsa_problem_identities
                  (exercise_id, source_platform, external_problem_id, canonical_url, rights_status,
                   license_name, license_url, copyright_holder, attribution_text, permission_reference,
                   reviewed_by, reviewed_at, rights_review_notes)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP(6), ?)
                """, exerciseId, source, externalId, url.isBlank() ? null : url, rights,
                license.isBlank() ? null : license, licenseUrl.isBlank() ? null : licenseUrl,
                holder.isBlank() ? null : holder, attribution.isBlank() ? null : attribution,
                permission.isBlank() ? null : permission, reviewer.getId(), notes);
        } catch (DuplicateKeyException duplicate) {
            throw new ResponseStatusException(HttpStatus.CONFLICT,
                "This source ID or canonical URL is already associated with another DSA exercise.");
        }
    }

    @Transactional
    public void registerSemanticSignature(long exerciseId, SemanticSignatureRequest request) {
        AppUser reviewer = currentUser.requireUser();
        String intent = normalizeSignature(required(request.algorithmicIntent(), 300, "algorithmicIntent"));
        String io = normalizeSignature(required(request.inputOutputSignature(), 300, "inputOutputSignature"));
        String constraints = normalizeSignature(required(request.constraintsSignature(), 300, "constraintsSignature"));
        String pattern = normalizeSignature(required(request.solutionPattern(), 120, "solutionPattern"));
        String notes = required(request.reviewNotes(), 2000, "reviewNotes");
        if (notes.length() < 12) badRequest("Semantic signature review notes must contain at least 12 characters.");
        Integer exists = jdbc.queryForObject("SELECT COUNT(*) FROM dsa_exercises WHERE id=?", Integer.class, exerciseId);
        if (exists == null || exists == 0) throw new ResponseStatusException(HttpStatus.NOT_FOUND, "DSA exercise was not found.");
        String digest = sha256(String.join("\\n", intent, io, constraints, pattern));
        try {
            jdbc.update("""
                INSERT INTO dsa_problem_semantic_signatures
                  (exercise_id, algorithmic_intent, input_output_signature, constraints_signature,
                   solution_pattern, semantic_sha256, normalization_version, reviewed_by, reviewed_at, review_notes)
                VALUES (?, ?, ?, ?, ?, ?, 'semantic-v1', ?, CURRENT_TIMESTAMP(6), ?)
                """, exerciseId, intent, io, constraints, pattern, digest, reviewer.getId(), notes);
        } catch (DuplicateKeyException duplicate) {
            throw new ResponseStatusException(HttpStatus.CONFLICT,
                "This exercise already has a semantic signature or the signature matches another exercise.");
        }
    }

    public Map<String, Object> batch(String batchKey) {
        currentUser.requireUser();
        List<Map<String, Object>> rows = jdbc.queryForList("""
            SELECT id, batch_key AS batchKey, source_description AS sourceDescription,
                   batch_status AS batchStatus, input_count AS inputCount,
                   inserted_count AS insertedCount, skipped_count AS skippedCount,
                   duplicate_count AS duplicateCount, rejected_count AS rejectedCount,
                   summary_json AS summaryJson, started_at AS startedAt, completed_at AS completedAt
            FROM dsa_problem_import_batches WHERE batch_key=?
            """, batchKey);
        if (rows.isEmpty()) throw new ResponseStatusException(HttpStatus.NOT_FOUND, "Import batch was not found.");
        return new LinkedHashMap<>(rows.getFirst());
    }

    private Match findMatch(CandidateData candidate, Map<String, Long> titleIndex) {
        if (!candidate.source().isBlank() && !candidate.externalId().isBlank()) {
            List<Map<String, Object>> rows = jdbc.queryForList("""
                SELECT i.exercise_id AS exerciseId
                FROM dsa_problem_identities i
                WHERE i.source_platform=? AND i.external_problem_id=? LIMIT 1
                """, candidate.source(), candidate.externalId());
            if (!rows.isEmpty()) return new Match("SOURCE_ID", ((Number) rows.getFirst().get("exerciseId")).longValue());
        }
        if (!candidate.canonicalUrl().isBlank()) {
            List<Map<String, Object>> rows = jdbc.queryForList("""
                SELECT i.exercise_id AS exerciseId
                FROM dsa_problem_identities i
                WHERE i.canonical_url=? LIMIT 1
                """, candidate.canonicalUrl());
            if (!rows.isEmpty()) return new Match("CANONICAL_URL", ((Number) rows.getFirst().get("exerciseId")).longValue());
        }
        if (candidate.fingerprint() != null) {
            List<Map<String, Object>> rows = jdbc.queryForList("""
                SELECT exercise_id AS exerciseId FROM dsa_problem_fingerprints
                WHERE fingerprint_type='STATEMENT' AND fingerprint_sha256=? LIMIT 1
                """, candidate.fingerprint());
            if (!rows.isEmpty()) return new Match("FINGERPRINT", ((Number) rows.getFirst().get("exerciseId")).longValue());
        }
        if (candidate.semanticSha256() != null) {
            List<Map<String, Object>> rows = jdbc.queryForList("""
                SELECT exercise_id AS exerciseId FROM dsa_problem_semantic_signatures
                WHERE semantic_sha256=? LIMIT 1
                """, candidate.semanticSha256());
            if (!rows.isEmpty()) return new Match("SEMANTIC_SIGNATURE", ((Number) rows.getFirst().get("exerciseId")).longValue());
        }
        Long titleMatch = titleIndex.get(candidate.normalizedTitle());
        if (titleMatch != null) return new Match("NORMALIZED_TITLE", titleMatch);
        return new Match("NO_MATCH", null);
    }

    private CandidateData validate(Candidate candidate) {
        if (candidate == null) badRequest("Candidate metadata cannot be null.");
        String title = required(candidate.title(), 240, "candidate.title");
        String source = optional(candidate.sourcePlatform(), 80, "candidate.sourcePlatform").toLowerCase(Locale.ROOT);
        String externalId = optional(candidate.externalProblemId(), 180, "candidate.externalProblemId");
        String url = optional(candidate.canonicalUrl(), 1000, "candidate.canonicalUrl");
        String topic = optional(candidate.topicSlug(), 140, "candidate.topicSlug");
        String difficulty = optional(candidate.difficulty(), 20, "candidate.difficulty").toUpperCase(Locale.ROOT);
        if (!difficulty.isBlank() && !DIFFICULTIES.contains(difficulty)) badRequest("Difficulty must be EASY, MEDIUM, or HARD.");
        String rights = optional(candidate.rightsStatus(), 32, "candidate.rightsStatus").toUpperCase(Locale.ROOT);
        if (rights.isBlank()) rights = "PENDING";
        if (!RIGHTS_STATES.contains(rights)) badRequest("Unsupported rights status.");
        String licenseName = optional(candidate.licenseName(), 180, "candidate.licenseName");
        String licenseUrl = optional(candidate.licenseUrl(), 1000, "candidate.licenseUrl");
        String copyrightHolder = optional(candidate.copyrightHolder(), 240, "candidate.copyrightHolder");
        String attributionText = optional(candidate.attributionText(), 10000, "candidate.attributionText");
        String permissionReference = optional(candidate.permissionReference(), 500, "candidate.permissionReference");
        if (!licenseUrl.isBlank() && !licenseUrl.startsWith("https://")) badRequest("License URLs must use HTTPS.");
        String algorithmicIntent = normalizeSignature(optional(candidate.algorithmicIntent(), 300, "candidate.algorithmicIntent"));
        String inputOutputSignature = normalizeSignature(optional(candidate.inputOutputSignature(), 300, "candidate.inputOutputSignature"));
        String constraintsSignature = normalizeSignature(optional(candidate.constraintsSignature(), 300, "candidate.constraintsSignature"));
        String solutionPattern = normalizeSignature(optional(candidate.solutionPattern(), 120, "candidate.solutionPattern"));
        int semanticParts = (algorithmicIntent.isBlank() ? 0 : 1) + (inputOutputSignature.isBlank() ? 0 : 1)
            + (constraintsSignature.isBlank() ? 0 : 1) + (solutionPattern.isBlank() ? 0 : 1);
        if (semanticParts != 0 && semanticParts != 4) badRequest("Semantic deduplication requires all four signature fields together.");
        String semanticSha256 = semanticParts == 4
            ? sha256(String.join("\\n", algorithmicIntent, inputOutputSignature, constraintsSignature, solutionPattern)) : null;
        if (!url.isBlank() && !url.startsWith("https://")) badRequest("Canonical source URLs must use HTTPS.");
        String fingerprint = optional(candidate.statementFingerprintSha256(), 64, "candidate.statementFingerprintSha256").toLowerCase(Locale.ROOT);
        if (!fingerprint.isBlank() && !fingerprint.matches("[a-f0-9]{64}")) badRequest("Statement fingerprint must be a SHA-256 hex digest.");
        if (!fingerprint.isBlank() && !Set.of("LICENSED", "PERMISSIONED", "USER_OWNED").contains(rights)) {
            badRequest("Statement fingerprints may only be stored when rights are LICENSED, PERMISSIONED, or USER_OWNED.");
        }
        if ("LICENSED".equals(rights) && (licenseName.isBlank() || licenseUrl.isBlank())) {
            badRequest("LICENSED candidates require a license name and HTTPS license URL.");
        }
        if ("PERMISSIONED".equals(rights) && permissionReference.isBlank()) {
            badRequest("PERMISSIONED candidates require a permission reference.");
        }
        if ("USER_OWNED".equals(rights) && copyrightHolder.isBlank() && permissionReference.isBlank()) {
            badRequest("USER_OWNED candidates require a copyright holder or ownership reference.");
        }
        // Rights state is evidence metadata only; no rights state authorizes automatic publication.
        return new CandidateData(title, source, externalId, url, topic, difficulty, rights, licenseName,
            licenseUrl, copyrightHolder, attributionText, permissionReference, algorithmicIntent, inputOutputSignature,
            constraintsSignature, solutionPattern, semanticSha256, normalizeTitle(title),
            fingerprint.isBlank() ? null : fingerprint);
    }

    static String normalizeSignature(String value) {
        String normalized = Normalizer.normalize(value, Normalizer.Form.NFKC).toLowerCase(Locale.ROOT);
        return normalized.replaceAll("[^\\p{L}\\p{N}]+", " ").trim().replaceAll("\\s+", " ");
    }

    static String normalizeTitle(String title) {
        String normalized = Normalizer.normalize(title, Normalizer.Form.NFKC).toLowerCase(Locale.ROOT);
        normalized = normalized.replaceAll("(?i)^(leetcode|hackerrank|codeforces|codechef)\\s*[-:#]\\s*", "");
        normalized = normalized.replaceAll("[^\\p{L}\\p{N}]+", " ").trim();
        return normalized.replaceAll("\\s+", " ");
    }

    private static String required(String value, int max, String field) {
        String result = value == null ? "" : value.trim();
        if (result.isBlank() || result.length() > max) badRequest(field + " is required and must not exceed " + max + " characters.");
        return result;
    }

    private static String optional(String value, int max, String field) {
        String result = value == null ? "" : value.trim();
        if (result.length() > max) badRequest(field + " must not exceed " + max + " characters.");
        return result;
    }

    private static String sha256(String value) {
        try { return HexFormat.of().formatHex(MessageDigest.getInstance("SHA-256").digest(value.getBytes(StandardCharsets.UTF_8))); }
        catch (NoSuchAlgorithmException ex) { throw new IllegalStateException("SHA-256 is unavailable.", ex); }
    }

    private static void badRequest(String message) {
        throw new ResponseStatusException(HttpStatus.BAD_REQUEST, message);
    }

    public record Candidate(String title, String sourcePlatform, String externalProblemId,
                            String canonicalUrl, String topicSlug, String difficulty,
                            String rightsStatus, String licenseName, String licenseUrl, String copyrightHolder,
                            String attributionText, String permissionReference, String algorithmicIntent,
                            String inputOutputSignature, String constraintsSignature, String solutionPattern,
                            String statementFingerprintSha256) {}
    public record BatchRequest(String batchKey, String sourceDescription, List<Candidate> candidates) {}
    public record ReviewRequest(String decision, String reviewNotes) {}
    public record IdentityRequest(String sourcePlatform, String externalProblemId, String canonicalUrl,
                                  String rightsStatus, String licenseName, String licenseUrl,
                                  String copyrightHolder, String attributionText, String permissionReference,
                                  String reviewNotes) {}
    public record SemanticSignatureRequest(String algorithmicIntent, String inputOutputSignature,
                                           String constraintsSignature, String solutionPattern, String reviewNotes) {}
    private record CandidateData(String title, String source, String externalId, String canonicalUrl,
                                 String topicSlug, String difficulty, String rightsStatus, String licenseName, String licenseUrl,
                                 String copyrightHolder, String attributionText, String permissionReference, String algorithmicIntent,
                                 String inputOutputSignature, String constraintsSignature, String solutionPattern,
                                 String semanticSha256, String normalizedTitle, String fingerprint) {}
    private record Match(String reason, Long exerciseId) {}
}
