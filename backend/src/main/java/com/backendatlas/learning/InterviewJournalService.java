package com.backendatlas.learning;

import com.backendatlas.auth.AppUser;
import com.backendatlas.auth.CurrentUserService;
import jakarta.persistence.EntityNotFoundException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.core.RowMapper;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.sql.Timestamp;
import java.time.LocalDateTime;
import java.util.List;

import static com.backendatlas.learning.InterviewJournalDtos.*;

@Service
public class InterviewJournalService {
    private static final int MAX_SESSIONS_PER_USER = 100;

    private static final String SELECT_COLUMNS = """
        SELECT id, role_title, company_name, scheduled_at, interview_type, status,
               confidence_rating, outcome, topics_covered, preparation_notes,
               reflection_notes, created_at, updated_at
        FROM personal_interview_sessions
        """;

    private static final RowMapper<SessionDto> MAPPER = (rs, rowNum) -> new SessionDto(
            rs.getLong("id"),
            rs.getString("role_title"),
            rs.getString("company_name"),
            rs.getTimestamp("scheduled_at").toLocalDateTime(),
            rs.getString("interview_type"),
            rs.getString("status"),
            rs.getObject("confidence_rating") == null ? null : rs.getInt("confidence_rating"),
            rs.getString("outcome"),
            rs.getString("topics_covered"),
            rs.getString("preparation_notes"),
            rs.getString("reflection_notes"),
            rs.getTimestamp("created_at").toLocalDateTime(),
            rs.getTimestamp("updated_at").toLocalDateTime()
    );

    private final JdbcTemplate jdbc;
    private final CurrentUserService currentUser;

    public InterviewJournalService(JdbcTemplate jdbc, CurrentUserService currentUser) {
        this.jdbc = jdbc;
        this.currentUser = currentUser;
    }

    @Transactional(readOnly = true)
    public List<SessionDto> list() {
        long userId = currentUser.requireUser().getId();
        return jdbc.query(SELECT_COLUMNS + """
            WHERE user_id=?
            ORDER BY CASE status
                WHEN 'PLANNED' THEN 0
                WHEN 'COMPLETED' THEN 1
                ELSE 2
            END, scheduled_at DESC, id DESC
            """, MAPPER, userId);
    }

    @Transactional(readOnly = true)
    public Summary summary() {
        long userId = currentUser.requireUser().getId();

        Integer total = jdbc.queryForObject(
                "SELECT COUNT(*) FROM personal_interview_sessions WHERE user_id=?",
                Integer.class, userId);
        Integer planned = countByStatus(userId, "PLANNED");
        Integer completed = countByStatus(userId, "COMPLETED");
        Integer cancelled = countByStatus(userId, "CANCELLED");
        int totalCount = zeroIfNull(total);
        int plannedCount = zeroIfNull(planned);
        int completedCount = zeroIfNull(completed);
        int cancelledCount = zeroIfNull(cancelled);

        Double averageConfidence = jdbc.queryForObject("""
            SELECT AVG(confidence_rating)
            FROM personal_interview_sessions
            WHERE user_id=? AND status='COMPLETED' AND confidence_rating IS NOT NULL
            """, Double.class, userId);

        LocalDateTime now = LocalDateTime.now();
        List<LocalDateTime> next = jdbc.query("""
            SELECT scheduled_at
            FROM personal_interview_sessions
            WHERE user_id=? AND status='PLANNED' AND scheduled_at>=?
            ORDER BY scheduled_at, id
            LIMIT 1
            """, (rs, rowNum) -> rs.getTimestamp(1).toLocalDateTime(),
                userId, Timestamp.valueOf(now));

        // The summary endpoint needs only the five most recent rows, not the full journal.
        List<SessionDto> recent = jdbc.query(SELECT_COLUMNS + """
            WHERE user_id=?
            ORDER BY CASE status
                WHEN 'PLANNED' THEN 0
                WHEN 'COMPLETED' THEN 1
                ELSE 2
            END, scheduled_at DESC, id DESC
            LIMIT 5
            """, MAPPER, userId);

        return new Summary(
                totalCount,
                plannedCount,
                completedCount,
                cancelledCount,
                averageConfidence,
                next.isEmpty() ? null : next.getFirst(),
                recent
        );
    }

    @Transactional
    public SessionDto create(SessionRequest request) {
        // Lock the owning account row so simultaneous creates cannot bypass the per-user cap.
        AppUser user = currentUser.requireUserForUpdate();
        long userId = user.getId();
        Integer count = jdbc.queryForObject(
                "SELECT COUNT(*) FROM personal_interview_sessions WHERE user_id=?",
                Integer.class, userId);
        if (count != null && count >= MAX_SESSIONS_PER_USER) {
            throw new IllegalArgumentException("You can save up to " + MAX_SESSIONS_PER_USER + " interview sessions.");
        }

        jdbc.update("""
            INSERT INTO personal_interview_sessions
                (user_id, role_title, company_name, scheduled_at, interview_type, status,
                 confidence_rating, outcome, topics_covered, preparation_notes, reflection_notes)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
                userId,
                clean(request.roleTitle()),
                blank(request.companyName()),
                Timestamp.valueOf(request.scheduledAt()),
                request.interviewType(),
                request.status(),
                request.confidenceRating(),
                blank(request.outcome()),
                blank(request.topicsCovered()),
                blank(request.preparationNotes()),
                blank(request.reflectionNotes()));

        Long id = jdbc.queryForObject("SELECT LAST_INSERT_ID()", Long.class);
        return find(id, userId);
    }

    @Transactional
    public SessionDto update(long id, SessionRequest request) {
        long userId = currentUser.requireUser().getId();
        int changed = jdbc.update("""
            UPDATE personal_interview_sessions
            SET role_title=?, company_name=?, scheduled_at=?, interview_type=?, status=?,
                confidence_rating=?, outcome=?, topics_covered=?, preparation_notes=?,
                reflection_notes=?, updated_at=CURRENT_TIMESTAMP(6)
            WHERE id=? AND user_id=?
            """,
                clean(request.roleTitle()),
                blank(request.companyName()),
                Timestamp.valueOf(request.scheduledAt()),
                request.interviewType(),
                request.status(),
                request.confidenceRating(),
                blank(request.outcome()),
                blank(request.topicsCovered()),
                blank(request.preparationNotes()),
                blank(request.reflectionNotes()),
                id,
                userId);

        if (changed != 1) throw new EntityNotFoundException("Interview session not found.");
        return find(id, userId);
    }

    @Transactional
    public void delete(long id) {
        long userId = currentUser.requireUser().getId();
        int changed = jdbc.update(
                "DELETE FROM personal_interview_sessions WHERE id=? AND user_id=?",
                id, userId);
        if (changed != 1) throw new EntityNotFoundException("Interview session not found.");
    }

    private Integer countByStatus(long userId, String status) {
        return jdbc.queryForObject("""
            SELECT COUNT(*) FROM personal_interview_sessions
            WHERE user_id=? AND status=?
            """, Integer.class, userId, status);
    }

    private int zeroIfNull(Integer value) {
        return value == null ? 0 : value;
    }

    private SessionDto find(Long id, long userId) {
        return jdbc.query(SELECT_COLUMNS + " WHERE id=? AND user_id=?",
                MAPPER, id, userId).stream().findFirst()
                .orElseThrow(() -> new EntityNotFoundException("Interview session not found."));
    }

    private String clean(String value) {
        return value == null ? "" : value.trim();
    }

    private String blank(String value) {
        return value == null || value.isBlank() ? null : value.trim();
    }
}
