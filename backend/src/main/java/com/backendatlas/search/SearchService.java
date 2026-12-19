package com.backendatlas.search;

import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.text.Normalizer;
import java.util.*;
import java.util.regex.Pattern;

@Service
@Transactional(readOnly = true)
public class SearchService {
    private static final Pattern LEADING_INTENT = Pattern.compile("^(what is|what are|who is|explain|define|learn|learning|tutorial on|tutorial for|guide to|how to learn|how do i learn)\\s+");
    private static final Map<String, String> ALIASES = Map.ofEntries(
        Map.entry("py", "python"), Map.entry("js", "javascript"), Map.entry("node", "javascript"),
        Map.entry("ts", "typescript"), Map.entry("cpp", "c++"), Map.entry("c plus plus", "c++"),
        Map.entry("c sharp", "c#"), Map.entry("csharp", "c#"), Map.entry("golang", "go"),
        Map.entry("rb", "ruby"), Map.entry("kt", "kotlin"), Map.entry("swift lang", "swift")
    );

    private final JdbcTemplate jdbc;
    public SearchService(JdbcTemplate jdbc) { this.jdbc = jdbc; }

    public Map<String, Object> search(String rawQuery, String rawType, Integer requestedLimit) {
        String original = rawQuery == null ? "" : rawQuery.trim();
        if (original.length() > 120) {
            throw new org.springframework.web.server.ResponseStatusException(
                org.springframework.http.HttpStatus.BAD_REQUEST, "Search query must not exceed 120 characters."
            );
        }
        String normalized = normalize(original);
        String type = normalizeType(rawType);
        int limit = requestedLimit == null ? 30 : Math.max(1, Math.min(requestedLimit, 50));

        List<Map<String, Object>> results = new ArrayList<>();
        SearchContext context = resolveLanguageContext(normalized);
        String contentTerm = context.topicTerm().isBlank() ? normalized : context.topicTerm();
        if (normalized.length() >= 2 || isSingleLetterLanguage(normalized)) {
            if (type.equals("ALL") || type.equals("LANGUAGES")) addLanguages(results, context.languageSlug() == null ? normalized : context.languageName());
            if (!contentTerm.isBlank() && contentTerm.length() >= 2) {
                if (type.equals("ALL") || type.equals("TOPICS")) addTopics(results, contentTerm, context.languageSlug());
                if (type.equals("ALL") || type.equals("REFERENCE")) addLearningContent(results, contentTerm, "REFERENCE", context.languageSlug());
                if (type.equals("ALL") || type.equals("TUTORIALS")) addLearningContent(results, contentTerm, "TUTORIAL", context.languageSlug());
                if (type.equals("ALL") || type.equals("INTERVIEWS")) addLearningContent(results, contentTerm, "INTERVIEW", context.languageSlug());
                if (type.equals("ALL") || type.equals("QUESTIONS")) addQuestionBank(results, contentTerm, context.languageSlug());
                if (type.equals("ALL") || type.equals("DSA")) addDsaTopics(results, contentTerm);
            }
        }

        results.sort(Comparator
            .comparingInt((Map<String, Object> item) -> (Integer) item.get("score")).reversed()
            .thenComparing(item -> String.valueOf(item.get("title")), String.CASE_INSENSITIVE_ORDER));
        int total = results.size();
        List<Map<String, Object>> limited = results.stream().limit(limit).toList();

        Map<String, Object> response = new LinkedHashMap<>();
        response.put("query", rawQuery == null ? "" : rawQuery.trim());
        response.put("normalizedQuery", normalized);
        response.put("intent", detectIntent(normalized, results));
        response.put("total", total);
        response.put("results", limited);
        response.put("suggestions", limited.stream().limit(8).map(item -> Map.of(
            "title", item.get("title"), "type", item.get("type"), "url", item.get("url"),
            "languageName", item.getOrDefault("languageName", "")
        )).toList());
        return response;
    }

    private void addLanguages(List<Map<String, Object>> out, String term) {
        String normalizedTerm = term.toLowerCase(Locale.ROOT);
        String exact = ALIASES.getOrDefault(normalizedTerm, normalizedTerm);
        String like = like(normalizedTerm);
        List<Map<String, Object>> rows = jdbc.queryForList("""
            SELECT l.id, l.name, l.slug, l.description, c.version_label AS versionLabel,
                   c.overview, c.official_docs_url AS officialDocsUrl,
                   (SELECT COUNT(*) FROM language_topics t WHERE t.language_id=l.id AND t.status='PUBLISHED') AS topicCount
            FROM languages l
            LEFT JOIN language_curricula c ON c.language_id=l.id AND c.status='PUBLISHED'
            WHERE l.active=TRUE AND (
                (?='c' AND (LOWER(l.name)=? OR LOWER(l.slug)=?)) OR
                (?<>'c' AND (LOWER(l.name)=? OR LOWER(l.slug)=? OR LOWER(l.name) LIKE CONCAT('%',?,'%')
                   OR LOWER(l.description) LIKE CONCAT('%',?,'%') OR LOWER(COALESCE(c.overview,'')) LIKE CONCAT('%',?,'%')))
            )
            ORDER BY CASE WHEN LOWER(l.name)=? OR LOWER(l.slug)=? THEN 0 ELSE 1 END, l.name
            LIMIT 20
            """, normalizedTerm, exact, exact, normalizedTerm, exact, exact, like, like, like, exact, exact);
        for (Map<String, Object> row : rows) {
            int score = lower(row.get("name")).equals(exact) || lower(row.get("slug")).equals(exact) ? 120 :
                lower(row.get("name")).startsWith(normalizedTerm) ? 85 : 60;
            add(out, "LANGUAGE", row.get("name"), row.get("description"), row.get("slug"),
                "/languages/" + row.get("slug"), null, null, row.get("versionLabel"), score, "language name or overview");
        }
        // Small, deterministic typo tolerance for language names only.
        if (rows.isEmpty() && normalizedTerm.length() >= 4) {
            List<Map<String, Object>> candidates = jdbc.queryForList("SELECT id,name,slug,description FROM languages WHERE active=TRUE");
            candidates.stream().filter(row -> distance(normalizedTerm, lower(row.get("name"))) <= 2)
                .limit(3).forEach(row -> add(out, "LANGUAGE", row.get("name"), row.get("description"), row.get("slug"),
                    "/languages/" + row.get("slug"), null, null, null, 55, "similar language name"));
        }
    }

    private void addTopics(List<Map<String, Object>> out, String term, String languageSlug) {
        String like = like(term);
        List<Map<String, Object>> rows = jdbc.queryForList("""
            SELECT t.id,t.title,t.slug,t.description,t.learning_level AS learningLevel,
                   l.name AS languageName,l.slug AS languageSlug
            FROM language_topics t JOIN languages l ON l.id=t.language_id
            WHERE t.status='PUBLISHED' AND l.active=TRUE
              AND (? = '' OR l.slug=?)
              AND (LOWER(t.title) LIKE CONCAT('%',?,'%') OR LOWER(t.slug) LIKE CONCAT('%',?,'%')
                   OR LOWER(COALESCE(t.description,'')) LIKE CONCAT('%',?,'%'))
            ORDER BY CASE WHEN LOWER(t.title)=? THEN 0 WHEN LOWER(t.title) LIKE CONCAT(?, '%') THEN 1 ELSE 2 END,
                     t.sort_order,t.title LIMIT 30
            """, languageSlug == null ? "" : languageSlug, languageSlug == null ? "" : languageSlug, like, like, like, term, like);
        for (Map<String, Object> row : rows) {
            String url = "/languages/" + row.get("languageSlug") + "?topic=" + row.get("slug");
            add(out, "TOPIC", row.get("title"), row.get("description"), row.get("slug"), url,
                row.get("languageName"), null, row.get("learningLevel"), 72, "topic title or description");
        }
    }

    private void addLearningContent(List<Map<String, Object>> out, String term, String contentType, String languageSlug) {
        String like = like(term);
        String sql;
        if (contentType.equals("REFERENCE")) {
            sql = """
                SELECT r.id,r.title,r.slug,r.summary,l.name AS languageName,l.slug AS languageSlug,
                       t.title AS topicTitle,t.slug AS topicSlug,r.language_version AS versionLabel
                FROM language_reference_articles r JOIN languages l ON l.id=r.language_id
                JOIN language_topics t ON t.id=r.topic_id AND t.language_id=r.language_id
                WHERE r.status='PUBLISHED' AND l.active=TRUE AND t.status='PUBLISHED' AND (? = '' OR l.slug=?) AND (LOWER(r.title) LIKE CONCAT('%',?,'%')
                  OR LOWER(COALESCE(r.summary,'')) LIKE CONCAT('%',?,'%') OR LOWER(t.title) LIKE CONCAT('%',?,'%'))
                ORDER BY CASE WHEN LOWER(r.title)=? THEN 0 WHEN LOWER(r.title) LIKE CONCAT(?, '%') THEN 1 ELSE 2 END,
                         r.title LIMIT 30
                """;
        } else if (contentType.equals("TUTORIAL")) {
            sql = """
                SELECT u.id,u.title,u.slug,u.summary,l.name AS languageName,l.slug AS languageSlug,
                       t.title AS topicTitle,t.slug AS topicSlug,u.difficulty AS versionLabel
                FROM tutorials u JOIN languages l ON l.id=u.language_id
                LEFT JOIN language_topics t ON t.id=u.topic_id AND t.language_id=u.language_id
                WHERE u.status='PUBLISHED' AND l.active=TRUE AND (u.topic_id IS NULL OR (t.id IS NOT NULL AND t.status='PUBLISHED')) AND (? = '' OR l.slug=?) AND (LOWER(u.title) LIKE CONCAT('%',?,'%')
                  OR LOWER(COALESCE(u.summary,'')) LIKE CONCAT('%',?,'%') OR LOWER(COALESCE(t.title,'')) LIKE CONCAT('%',?,'%'))
                ORDER BY CASE WHEN LOWER(u.title)=? THEN 0 WHEN LOWER(u.title) LIKE CONCAT(?, '%') THEN 1 ELSE 2 END,
                         u.title LIMIT 30
                """;
        } else {
            sql = """
                SELECT i.id,i.title,i.slug,i.question_text AS summary,l.name AS languageName,l.slug AS languageSlug,
                       t.title AS topicTitle,t.slug AS topicSlug,i.difficulty AS versionLabel
                FROM interview_questions i JOIN languages l ON l.id=i.language_id
                LEFT JOIN language_topics t ON t.id=i.topic_id AND t.language_id=i.language_id
                WHERE i.status='PUBLISHED' AND l.active=TRUE AND (i.topic_id IS NULL OR (t.id IS NOT NULL AND t.status='PUBLISHED')) AND (? = '' OR l.slug=?) AND (LOWER(i.title) LIKE CONCAT('%',?,'%')
                  OR LOWER(i.question_text) LIKE CONCAT('%',?,'%') OR LOWER(COALESCE(t.title,'')) LIKE CONCAT('%',?,'%'))
                ORDER BY CASE WHEN LOWER(i.title)=? THEN 0 WHEN LOWER(i.title) LIKE CONCAT(?, '%') THEN 1 ELSE 2 END,
                         i.title LIMIT 30
                """;
        }
        List<Map<String, Object>> rows = jdbc.queryForList(sql, languageSlug == null ? "" : languageSlug, languageSlug == null ? "" : languageSlug, like, like, like, term, like);
        String type = contentType.equals("REFERENCE") ? "REFERENCE" : contentType.equals("TUTORIAL") ? "TUTORIAL" : "INTERVIEW";
        String path = contentType.equals("REFERENCE") ? "/reference/" : contentType.equals("TUTORIAL") ? "/tutorials/" : "/interviews/";
        for (Map<String, Object> row : rows) {
            String description = String.valueOf(row.getOrDefault("summary", ""));
            add(out, type, row.get("title"), description, row.get("slug"), path + row.get("id"),
                row.get("languageName"), row.get("topicTitle"), row.get("versionLabel"),
                lower(row.get("title")).equals(term) ? 105 : 68, contentType.toLowerCase(Locale.ROOT) + " title, summary or topic");
        }
    }


    private void addDsaTopics(List<Map<String, Object>> out, String term) {
        String like = like(term);
        List<Map<String, Object>> rows = jdbc.queryForList("""
            SELECT t.id, t.title, t.slug, t.summary, t.level, c.title AS categoryTitle
            FROM dsa_topics t JOIN dsa_categories c ON c.id=t.category_id
            WHERE t.status='PUBLISHED' AND c.status='PUBLISHED'
              AND (LOWER(t.title) LIKE CONCAT('%',?,'%') OR LOWER(t.slug) LIKE CONCAT('%',?,'%')
                   OR LOWER(COALESCE(t.summary,'')) LIKE CONCAT('%',?,'%')
                   OR LOWER(c.title) LIKE CONCAT('%',?,'%'))
            ORDER BY CASE WHEN LOWER(t.title)=? THEN 0 WHEN LOWER(t.title) LIKE CONCAT(?, '%') THEN 1 ELSE 2 END,
                     c.sort_order, t.sort_order, t.title LIMIT 30
            """, like, like, like, like, term, like);
        for (Map<String, Object> row : rows) {
            add(out, "DSA_TOPIC", row.get("title"), row.get("summary"), row.get("slug"),
                "/dsa/" + row.get("slug"), null, row.get("categoryTitle"), row.get("level"),
                lower(row.get("title")).equals(term) ? 100 : 74, "DSA topic title, category, or summary");
        }
    }

    private void addQuestionBank(List<Map<String, Object>> out, String term, String languageSlug) {
        String like = like(term);
        List<Map<String, Object>> rows = jdbc.queryForList("""
            SELECT q.id,q.title,q.short_answer AS summary,q.difficulty,
                   l.name AS languageName,l.slug AS languageSlug,t.title AS topicTitle
            FROM questions q JOIN topics t ON t.id=q.topic_id
            JOIN technologies tech ON tech.id=t.technology_id
            JOIN languages l ON l.id=tech.language_id
            WHERE q.published=TRUE AND t.active=TRUE AND tech.active=TRUE AND l.active=TRUE AND (? = '' OR l.slug=?) AND (LOWER(q.title) LIKE CONCAT('%',?,'%')
              OR LOWER(q.short_answer) LIKE CONCAT('%',?,'%') OR LOWER(q.detailed_answer) LIKE CONCAT('%',?,'%')
              OR LOWER(COALESCE(q.tags,'')) LIKE CONCAT('%',?,'%') OR LOWER(t.title) LIKE CONCAT('%',?,'%')
              OR LOWER(tech.name) LIKE CONCAT('%',?,'%') OR LOWER(l.name) LIKE CONCAT('%',?,'%'))
            ORDER BY CASE WHEN LOWER(q.title)=? THEN 0 WHEN LOWER(q.title) LIKE CONCAT(?, '%') THEN 1 ELSE 2 END,
                     q.title LIMIT 30
            """, languageSlug == null ? "" : languageSlug, languageSlug == null ? "" : languageSlug, like, like, like, like, like, like, like, term, like);
        for (Map<String, Object> row : rows) {
            add(out, "QUESTION", row.get("title"), row.get("summary"), null,
                "/questions/" + row.get("id"), row.get("languageName"), row.get("topicTitle"), row.get("difficulty"),
                lower(row.get("title")).equals(term) ? 100 : 62, "question bank");
        }
    }

    private void add(List<Map<String, Object>> out, String type, Object title, Object description, Object slug,
                     String url, Object languageName, Object topicTitle, Object meta, int score, String matchedIn) {
        Map<String, Object> item = new LinkedHashMap<>();
        item.put("type", type); item.put("title", title == null ? "" : title);
        item.put("description", description == null ? "" : description);
        item.put("slug", slug); item.put("url", url);
        item.put("languageName", languageName == null ? "" : languageName);
        item.put("topicTitle", topicTitle == null ? "" : topicTitle);
        item.put("meta", meta == null ? "" : meta);
        item.put("score", score); item.put("matchedIn", matchedIn);
        out.add(item);
    }

    private String normalize(String input) {
        String value = Normalizer.normalize(input.toLowerCase(Locale.ROOT), Normalizer.Form.NFKC)
            .replaceAll("[?!.,:;]+$", "").replaceAll("\\s+", " ").trim();
        value = LEADING_INTENT.matcher(value).replaceFirst("");
        value = value.replaceAll("^(the|a|an)\\s+", "").trim();
        if (ALIASES.containsKey(value)) return ALIASES.get(value);
        for (String alias : ALIASES.keySet().stream().sorted(Comparator.comparingInt(String::length).reversed()).toList()) {
            if (value.startsWith(alias + " ")) return ALIASES.get(alias) + value.substring(alias.length());
        }
        return value;
    }
    private record SearchContext(String languageName, String languageSlug, String topicTerm) {}

    private SearchContext resolveLanguageContext(String term) {
        if (term == null || term.isBlank()) return new SearchContext(null, null, "");
        List<Map<String, Object>> languages = jdbc.queryForList("SELECT name,slug FROM languages WHERE active=TRUE ORDER BY CHAR_LENGTH(name) DESC");
        for (Map<String, Object> language : languages) {
            String name = lower(language.get("name"));
            if (term.equals(name)) return new SearchContext(String.valueOf(language.get("name")), String.valueOf(language.get("slug")), "");
            if (term.startsWith(name + " ")) return new SearchContext(String.valueOf(language.get("name")), String.valueOf(language.get("slug")), term.substring(name.length()).trim());
        }
        return new SearchContext(null, null, term);
    }

    private String normalizeType(String type) {
        if (type == null || type.isBlank()) return "ALL";
        String value = type.trim().toUpperCase(Locale.ROOT);
        return Set.of("ALL", "LANGUAGES", "TOPICS", "REFERENCE", "TUTORIALS", "INTERVIEWS", "QUESTIONS", "DSA").contains(value) ? value : "ALL";
    }
    private String detectIntent(String term, List<Map<String, Object>> results) {
        if (results.stream().anyMatch(r -> "LANGUAGE".equals(r.get("type")) && (lower(r.get("slug")).equals(term) || term.startsWith(lower(r.get("slug")) + " ")))) return "LANGUAGE_OVERVIEW";
        if (results.stream().anyMatch(r -> "TOPIC".equals(r.get("type")))) return "TOPIC_LOOKUP";
        return "CONTENT_SEARCH";
    }
    private boolean isSingleLetterLanguage(String term) { return Set.of("c").contains(term); }
    private String like(String value) { return value.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_"); }
    private String lower(Object value) { return value == null ? "" : value.toString().toLowerCase(Locale.ROOT); }
    private int distance(String a, String b) {
        int[] prev = new int[b.length() + 1], curr = new int[b.length() + 1];
        for (int j=0;j<=b.length();j++) prev[j]=j;
        for (int i=1;i<=a.length();i++) {
            curr[0]=i;
            for (int j=1;j<=b.length();j++) curr[j]=Math.min(Math.min(curr[j-1]+1,prev[j]+1),prev[j-1]+(a.charAt(i-1)==b.charAt(j-1)?0:1));
            int[] swap=prev;prev=curr;curr=swap;
        }
        return prev[b.length()];
    }
}
