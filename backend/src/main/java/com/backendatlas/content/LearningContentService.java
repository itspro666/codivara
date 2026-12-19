package com.backendatlas.content;

import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.server.ResponseStatusException;
import org.springframework.http.HttpStatus;
import java.util.List;
import java.util.Map;

@Service
@Transactional(readOnly = true)
public class LearningContentService {
    private final JdbcTemplate jdbc;
    public LearningContentService(JdbcTemplate jdbc) { this.jdbc = jdbc; }

    public List<Map<String,Object>> languages() {
        return jdbc.queryForList("""
            SELECT l.id, l.name, l.slug, l.description, c.version_label AS versionLabel,
                   c.overview, c.official_docs_url AS officialDocsUrl, COUNT(t.id) AS topicCount
            FROM languages l JOIN language_curricula c ON c.language_id=l.id AND c.status='PUBLISHED'
            LEFT JOIN language_topics t ON t.language_id=l.id AND t.status='PUBLISHED'
            WHERE l.active=TRUE
            GROUP BY l.id,l.name,l.slug,l.description,c.version_label,c.overview,c.official_docs_url
            ORDER BY l.name
            """);
    }
    public Map<String,Object> language(String slug) {
        return one("""
            SELECT l.id,l.name,l.slug,l.description,c.version_label AS versionLabel,c.overview,
                   c.audience,c.official_docs_url AS officialDocsUrl
            FROM languages l JOIN language_curricula c ON c.language_id=l.id
            WHERE l.slug=? AND l.active=TRUE AND c.status='PUBLISHED'
            """, slug);
    }
    public List<Map<String,Object>> topics(String slug, String level) {
        String sql = """
            SELECT t.id,t.parent_id AS parentId,t.title,t.slug,t.description,t.learning_level AS learningLevel,t.sort_order AS sortOrder,
                   (SELECT COUNT(*) FROM language_reference_articles r WHERE r.topic_id=t.id AND r.status='PUBLISHED') AS referenceCount,
                   (SELECT COUNT(*) FROM tutorials u WHERE u.topic_id=t.id AND u.status='PUBLISHED') AS tutorialCount,
                   (SELECT COUNT(*) FROM interview_questions q WHERE q.topic_id=t.id AND q.status='PUBLISHED') AS interviewCount
            FROM language_topics t JOIN languages l ON l.id=t.language_id
            WHERE l.slug=? AND l.active=TRUE AND t.status='PUBLISHED'
            """ + (level == null || level.isBlank() ? "" : " AND t.learning_level=?") + " ORDER BY t.sort_order";
        return level == null || level.isBlank()
            ? jdbc.queryForList(sql, slug)
            : jdbc.queryForList(sql, slug, level.toUpperCase());
    }
    public List<Map<String,Object>> references(String language, String topic, String q) {
        String term=q==null?"":q.trim();
        validateSearchTerm(term);
        String sql="""
            SELECT r.id,r.title,r.slug,r.summary,r.language_version AS languageVersion,
                   l.name AS languageName,l.slug AS languageSlug,t.title AS topicTitle,t.slug AS topicSlug
            FROM language_reference_articles r JOIN languages l ON l.id=r.language_id
            JOIN language_topics t ON t.id=r.topic_id AND t.language_id=r.language_id
            WHERE r.status='PUBLISHED' AND l.active=TRUE AND t.status='PUBLISHED'
            """ + (language==null||language.isBlank()?"":" AND l.slug=?") +
            (topic==null||topic.isBlank()?"":" AND t.slug=?") +
            " AND (?='' OR r.title LIKE CONCAT('%',?,'%') OR r.summary LIKE CONCAT('%',?,'%')) ORDER BY l.name,t.sort_order,r.title";
        java.util.List<Object> args=new java.util.ArrayList<>();
        if(language!=null&&!language.isBlank()) args.add(language);
        if(topic!=null&&!topic.isBlank()) args.add(topic);
        java.util.Collections.addAll(args,term,term,term);
        return jdbc.queryForList(sql,args.toArray());
    }
    public Map<String,Object> reference(long id) {
        Map<String,Object> result = one("""
            SELECT r.id,r.title,r.slug,r.summary,r.content_markdown AS contentMarkdown,
                   r.code_language AS codeLanguage,r.language_version AS languageVersion,
                   r.code_example AS codeExample,r.expected_output AS expectedOutput,
                   r.explanation,r.common_mistakes AS commonMistakes,r.best_practices AS bestPractices,
                   r.official_source_url AS officialSourceUrl,
                   (SELECT s.source_section_hint FROM learning_content_sources s WHERE s.content_type='REFERENCE' AND s.content_id=r.id AND s.source_review_status='VERIFIED' ORDER BY s.id DESC LIMIT 1) AS sourceSection,
                   (SELECT s.source_version FROM learning_content_sources s WHERE s.content_type='REFERENCE' AND s.content_id=r.id AND s.source_review_status='VERIFIED' ORDER BY s.id DESC LIMIT 1) AS sourceVersion,
                   l.name AS languageName,l.slug AS languageSlug,
                   t.id AS topicId,t.title AS topicTitle,t.slug AS topicSlug
            FROM language_reference_articles r JOIN languages l ON l.id=r.language_id
            JOIN language_topics t ON t.id=r.topic_id AND t.language_id=r.language_id
            WHERE r.id=? AND r.status='PUBLISHED' AND l.active=TRUE AND t.status='PUBLISHED'
            """, id);
        result.put("relatedContent", relatedContent("REFERENCE", id));
        return result;
    }
    public List<Map<String,Object>> tutorials(String language, String topic, String q, String difficulty) {
        String term=q==null?"":q.trim(), level=difficulty==null?"":difficulty.trim().toUpperCase();
        validateSearchTerm(term);
        String sql="""
            SELECT u.id,u.title,u.slug,u.summary,u.difficulty,u.estimated_minutes AS estimatedMinutes,
                   l.name AS languageName,l.slug AS languageSlug,t.title AS topicTitle,t.slug AS topicSlug
            FROM tutorials u JOIN languages l ON l.id=u.language_id
            LEFT JOIN language_topics t ON t.id=u.topic_id AND t.language_id=u.language_id AND t.language_id=u.language_id
            WHERE u.status='PUBLISHED' AND l.active=TRUE AND (t.id IS NULL OR t.status='PUBLISHED')
            """ + (language==null||language.isBlank()?"":" AND l.slug=?") +
            (topic==null||topic.isBlank()?"":" AND t.slug=?") +
            " AND (?='' OR u.difficulty=?) AND (?='' OR u.title LIKE CONCAT('%',?,'%') OR u.summary LIKE CONCAT('%',?,'%')) ORDER BY l.name,u.difficulty,u.title";
        java.util.List<Object> args=new java.util.ArrayList<>();
        if(language!=null&&!language.isBlank()) args.add(language);
        if(topic!=null&&!topic.isBlank()) args.add(topic);
        java.util.Collections.addAll(args,level,level,term,term,term);
        return jdbc.queryForList(sql,args.toArray());
    }
    public Map<String,Object> tutorial(long id) {
        Map<String,Object> result = one("""
            SELECT u.id,u.title,u.slug,u.summary,u.difficulty,u.estimated_minutes AS estimatedMinutes,
                   u.prerequisites,u.content_markdown AS contentMarkdown,u.code_language AS codeLanguage,
                   u.language_version AS languageVersion,u.code_example AS codeExample,
                   u.expected_output AS expectedOutput,u.walkthrough,u.project_exercise AS projectExercise,u.official_source_url AS officialSourceUrl,
                   (SELECT s.source_section_hint FROM learning_content_sources s WHERE s.content_type='TUTORIAL' AND s.content_id=u.id AND s.source_review_status='VERIFIED' ORDER BY s.id DESC LIMIT 1) AS sourceSection,
                   (SELECT s.source_version FROM learning_content_sources s WHERE s.content_type='TUTORIAL' AND s.content_id=u.id AND s.source_review_status='VERIFIED' ORDER BY s.id DESC LIMIT 1) AS sourceVersion,
                   l.name AS languageName,l.slug AS languageSlug,t.id AS topicId,t.title AS topicTitle,t.slug AS topicSlug
            FROM tutorials u JOIN languages l ON l.id=u.language_id
            LEFT JOIN language_topics t ON t.id=u.topic_id AND t.language_id=u.language_id AND t.language_id=u.language_id
            WHERE u.id=? AND u.status='PUBLISHED' AND l.active=TRUE AND (t.id IS NULL OR t.status='PUBLISHED')
            """, id);
        result.put("relatedContent", relatedContent("TUTORIAL", id));
        return result;
    }
    public List<Map<String,Object>> interviews(String language, String topic, String difficulty, String q) {
        String level=difficulty==null?"":difficulty.trim().toUpperCase(), term=q==null?"":q.trim();
        validateSearchTerm(term);
        String sql="""
            SELECT i.id,i.title,i.slug,i.question_text AS questionText,i.difficulty,
                   i.experience_level AS experienceLevel,l.name AS languageName,l.slug AS languageSlug,
                   t.title AS topicTitle,t.slug AS topicSlug
            FROM interview_questions i JOIN languages l ON l.id=i.language_id
            LEFT JOIN language_topics t ON t.id=i.topic_id AND t.language_id=i.language_id AND t.language_id=i.language_id
            WHERE i.status='PUBLISHED' AND l.active=TRUE AND (t.id IS NULL OR t.status='PUBLISHED')
            """ + (language==null||language.isBlank()?"":" AND l.slug=?") +
            (topic==null||topic.isBlank()?"":" AND t.slug=?") +
            " AND (?='' OR i.difficulty=?) AND (?='' OR i.title LIKE CONCAT('%',?,'%') OR i.question_text LIKE CONCAT('%',?,'%')) ORDER BY l.name,i.difficulty,i.title";
        java.util.List<Object> args=new java.util.ArrayList<>();
        if(language!=null&&!language.isBlank()) args.add(language);
        if(topic!=null&&!topic.isBlank()) args.add(topic);
        java.util.Collections.addAll(args,level,level,term,term,term);
        return jdbc.queryForList(sql,args.toArray());
    }
    public Map<String,Object> interview(long id) {
        Map<String,Object> result = one("""
            SELECT i.id,i.title,i.slug,i.question_text AS questionText,i.short_answer AS shortAnswer,
                   i.detailed_answer AS detailedAnswer,i.difficulty,i.experience_level AS experienceLevel,
                   i.code_language AS codeLanguage,i.language_version AS languageVersion,i.code_example AS codeExample,i.expected_output AS expectedOutput,
                   i.follow_up_questions AS followUpQuestions,i.interviewer_intent AS interviewerIntent,
                   i.official_source_url AS officialSourceUrl,
                   (SELECT s.source_section_hint FROM learning_content_sources s WHERE s.content_type='INTERVIEW' AND s.content_id=i.id AND s.source_review_status='VERIFIED' ORDER BY s.id DESC LIMIT 1) AS sourceSection,
                   (SELECT s.source_version FROM learning_content_sources s WHERE s.content_type='INTERVIEW' AND s.content_id=i.id AND s.source_review_status='VERIFIED' ORDER BY s.id DESC LIMIT 1) AS sourceVersion,
                   l.name AS languageName,l.slug AS languageSlug,
                   t.id AS topicId,t.title AS topicTitle,t.slug AS topicSlug
            FROM interview_questions i JOIN languages l ON l.id=i.language_id
            LEFT JOIN language_topics t ON t.id=i.topic_id AND t.language_id=i.language_id AND t.language_id=i.language_id
            WHERE i.id=? AND i.status='PUBLISHED' AND l.active=TRUE AND (t.id IS NULL OR t.status='PUBLISHED')
            """, id);
        result.put("relatedContent", relatedContent("INTERVIEW", id));
        return result;
    }

    private List<Map<String,Object>> relatedContent(String type, long id) {
        String sql = switch (type) {
            case "REFERENCE" -> """
                SELECT 'TUTORIAL' AS contentType,u.id,u.title,l.slug AS languageSlug,t.slug AS topicSlug
                FROM learning_content_links x JOIN tutorials u ON x.target_type='TUTORIAL' AND x.target_id=u.id
                JOIN languages l ON l.id=u.language_id LEFT JOIN language_topics t ON t.id=u.topic_id AND t.language_id=u.language_id AND t.language_id=u.language_id
                WHERE x.source_type='REFERENCE' AND x.source_id=? AND u.status='PUBLISHED' AND l.active=TRUE AND (t.id IS NULL OR t.status='PUBLISHED')
                ORDER BY u.title
                """;
            case "TUTORIAL" -> """
                SELECT 'REFERENCE' AS contentType,r.id,r.title,l.slug AS languageSlug,t.slug AS topicSlug
                FROM learning_content_links x JOIN language_reference_articles r ON x.source_type='REFERENCE' AND x.source_id=r.id
                JOIN languages l ON l.id=r.language_id JOIN language_topics t ON t.id=r.topic_id AND t.language_id=r.language_id
                WHERE x.target_type='TUTORIAL' AND x.target_id=? AND r.status='PUBLISHED' AND l.active=TRUE AND t.status='PUBLISHED'
                UNION ALL
                SELECT 'INTERVIEW' AS contentType,q.id,q.title,l.slug AS languageSlug,t.slug AS topicSlug
                FROM learning_content_links x JOIN interview_questions q ON x.target_type='INTERVIEW_QUESTION' AND x.target_id=q.id
                JOIN languages l ON l.id=q.language_id LEFT JOIN language_topics t ON t.id=q.topic_id AND t.language_id=q.language_id
                WHERE x.source_type='TUTORIAL' AND x.source_id=? AND q.status='PUBLISHED' AND l.active=TRUE AND (t.id IS NULL OR t.status='PUBLISHED')
                """;
            case "INTERVIEW" -> """
                SELECT 'TUTORIAL' AS contentType,u.id,u.title,l.slug AS languageSlug,t.slug AS topicSlug
                FROM learning_content_links x JOIN tutorials u ON x.source_type='TUTORIAL' AND x.source_id=u.id
                JOIN languages l ON l.id=u.language_id LEFT JOIN language_topics t ON t.id=u.topic_id AND t.language_id=u.language_id AND t.language_id=u.language_id
                WHERE x.target_type='INTERVIEW_QUESTION' AND x.target_id=? AND u.status='PUBLISHED' AND l.active=TRUE AND (t.id IS NULL OR t.status='PUBLISHED')
                ORDER BY u.title
                """;
            default -> throw new IllegalArgumentException("Unsupported learning content type.");
        };
        return type.equals("TUTORIAL") ? jdbc.queryForList(sql,id,id) : jdbc.queryForList(sql,id);
    }


    public Map<String,Object> referencesPage(String language, String topic, String q, int page, int size) {
        String term=q==null?"":q.trim(); validateSearchTerm(term);
        String where = " FROM language_reference_articles r JOIN languages l ON l.id=r.language_id JOIN language_topics t ON t.id=r.topic_id AND t.language_id=r.language_id WHERE r.status='PUBLISHED' AND l.active=TRUE AND t.status='PUBLISHED' AND (? IS NULL OR l.slug=?) AND (? IS NULL OR t.slug=?) AND (?='' OR r.title LIKE CONCAT('%',?,'%') OR r.summary LIKE CONCAT('%',?,'%'))";
        Object[] args={blankToNull(language),blankToNull(language),blankToNull(topic),blankToNull(topic),term,term,term};
        return pageResult("SELECT r.id,r.title,r.slug,r.summary,r.language_version AS languageVersion,l.name AS languageName,l.slug AS languageSlug,t.title AS topicTitle,t.slug AS topicSlug"+where+" ORDER BY l.name,t.sort_order,r.title","SELECT COUNT(*)"+where,args,page,size);
    }
    public Map<String,Object> tutorialsPage(String language, String topic, String q, String difficulty, int page, int size) {
        String term=q==null?"":q.trim(), level=difficulty==null?"":difficulty.trim().toUpperCase(); validateSearchTerm(term);
        String where = " FROM tutorials u JOIN languages l ON l.id=u.language_id LEFT JOIN language_topics t ON t.id=u.topic_id AND t.language_id=u.language_id AND t.language_id=u.language_id WHERE u.status='PUBLISHED' AND l.active=TRUE AND (t.id IS NULL OR t.status='PUBLISHED') AND (? IS NULL OR l.slug=?) AND (? IS NULL OR t.slug=?) AND (?='' OR u.difficulty=?) AND (?='' OR u.title LIKE CONCAT('%',?,'%') OR u.summary LIKE CONCAT('%',?,'%'))";
        Object[] args={blankToNull(language),blankToNull(language),blankToNull(topic),blankToNull(topic),level,level,term,term,term};
        return pageResult("SELECT u.id,u.title,u.slug,u.summary,u.difficulty,u.estimated_minutes AS estimatedMinutes,l.name AS languageName,l.slug AS languageSlug,t.title AS topicTitle,t.slug AS topicSlug"+where+" ORDER BY l.name,u.difficulty,u.title","SELECT COUNT(*)"+where,args,page,size);
    }
    public Map<String,Object> interviewsPage(String language, String topic, String difficulty, String q, int page, int size) {
        String term=q==null?"":q.trim(), level=difficulty==null?"":difficulty.trim().toUpperCase(); validateSearchTerm(term);
        String where = " FROM interview_questions i JOIN languages l ON l.id=i.language_id LEFT JOIN language_topics t ON t.id=i.topic_id AND t.language_id=i.language_id AND t.language_id=i.language_id WHERE i.status='PUBLISHED' AND l.active=TRUE AND (t.id IS NULL OR t.status='PUBLISHED') AND (? IS NULL OR l.slug=?) AND (? IS NULL OR t.slug=?) AND (?='' OR i.difficulty=?) AND (?='' OR i.title LIKE CONCAT('%',?,'%') OR i.question_text LIKE CONCAT('%',?,'%'))";
        Object[] args={blankToNull(language),blankToNull(language),blankToNull(topic),blankToNull(topic),level,level,term,term,term};
        return pageResult("SELECT i.id,i.title,i.slug,i.question_text AS questionText,i.difficulty,i.experience_level AS experienceLevel,l.name AS languageName,l.slug AS languageSlug,t.title AS topicTitle,t.slug AS topicSlug"+where+" ORDER BY l.name,i.difficulty,i.title","SELECT COUNT(*)"+where,args,page,size);
    }
    private Map<String,Object> pageResult(String dataSql,String countSql,Object[] args,int page,int size) {
        if(page<0||size<1||size>100) throw new ResponseStatusException(HttpStatus.BAD_REQUEST,"Page must be non-negative and size must be between 1 and 100.");
        long total=jdbc.queryForObject(countSql,Long.class,args); long offset=(long)page*size;
        List<Map<String,Object>> content=offset>Integer.MAX_VALUE?List.of():jdbc.queryForList(dataSql+" LIMIT ? OFFSET ?",append(args,size,(int)offset));
        Map<String,Object> result=new java.util.LinkedHashMap<>(); result.put("content",content); result.put("page",page); result.put("size",size); result.put("totalElements",total); result.put("totalPages",(int)Math.ceil((double)total/size)); result.put("first",page==0); result.put("last",offset+content.size()>=total); return result;
    }
    private Object[] append(Object[] args,Object... extra) { Object[] combined=java.util.Arrays.copyOf(args,args.length+extra.length); System.arraycopy(extra,0,combined,args.length,extra.length); return combined; }
    private String blankToNull(String value) { return value==null||value.isBlank()?null:value.trim(); }

    private void validateSearchTerm(String term) {
        if (term.length() > 120) {
            throw new ResponseStatusException(HttpStatus.BAD_REQUEST,
                    "Search term must not exceed 120 characters.");
        }
    }

    private Map<String,Object> one(String sql,Object... args) {
        try { return jdbc.queryForMap(sql,args); }
        catch (org.springframework.dao.EmptyResultDataAccessException ex) {
            throw new ResponseStatusException(HttpStatus.NOT_FOUND,"Learning content was not found.");
        }
    }
}
