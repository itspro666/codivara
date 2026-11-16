package com.backendatlas.learning;

import com.backendatlas.auth.CurrentUserService;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.core.RowMapper;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import jakarta.persistence.EntityNotFoundException;
import java.sql.Timestamp;
import java.time.LocalDateTime;
import java.util.List;
import static com.backendatlas.learning.InterviewJournalDtos.*;

@Service
public class InterviewJournalService {
    private final JdbcTemplate jdbc;
    private final CurrentUserService currentUser;
    public InterviewJournalService(JdbcTemplate jdbc,CurrentUserService currentUser){this.jdbc=jdbc;this.currentUser=currentUser;}
    private static final RowMapper<SessionDto> MAPPER=(rs,n)->new SessionDto(rs.getLong("id"),rs.getString("role_title"),rs.getString("company_name"),
        rs.getTimestamp("scheduled_at").toLocalDateTime(),rs.getString("interview_type"),rs.getString("status"),
        (rs.getObject("confidence_rating")==null?null:rs.getInt("confidence_rating")),rs.getString("outcome"),rs.getString("topics_covered"),
        rs.getString("preparation_notes"),rs.getString("reflection_notes"),rs.getTimestamp("created_at").toLocalDateTime(),rs.getTimestamp("updated_at").toLocalDateTime());
    @Transactional(readOnly=true) public List<SessionDto> list(){long uid=currentUser.requireUser().getId();return jdbc.query("SELECT * FROM personal_interview_sessions WHERE user_id=? ORDER BY CASE status WHEN 'PLANNED' THEN 0 WHEN 'COMPLETED' THEN 1 ELSE 2 END, scheduled_at DESC, id DESC",MAPPER,uid);}
    @Transactional(readOnly=true) public Summary summary(){long uid=currentUser.requireUser().getId();List<SessionDto> all=list();
        Integer planned=jdbc.queryForObject("SELECT COUNT(*) FROM personal_interview_sessions WHERE user_id=? AND status='PLANNED'",Integer.class,uid);
        Integer completed=jdbc.queryForObject("SELECT COUNT(*) FROM personal_interview_sessions WHERE user_id=? AND status='COMPLETED'",Integer.class,uid);
        Integer cancelled=jdbc.queryForObject("SELECT COUNT(*) FROM personal_interview_sessions WHERE user_id=? AND status='CANCELLED'",Integer.class,uid);
        Double avg=jdbc.queryForObject("SELECT AVG(confidence_rating) FROM personal_interview_sessions WHERE user_id=? AND status='COMPLETED' AND confidence_rating IS NOT NULL",Double.class,uid);
        List<LocalDateTime> next=jdbc.query("SELECT scheduled_at FROM personal_interview_sessions WHERE user_id=? AND status='PLANNED' AND scheduled_at>=? ORDER BY scheduled_at LIMIT 1",(rs,n)->rs.getTimestamp(1).toLocalDateTime(),uid,Timestamp.valueOf(LocalDateTime.now()));
        return new Summary(all.size(),planned==null?0:planned,completed==null?0:completed,cancelled==null?0:cancelled,avg,next.isEmpty()?null:next.get(0),all.stream().limit(5).toList());}
    @Transactional public SessionDto create(SessionRequest r){long uid=currentUser.requireUser().getId();jdbc.queryForObject("SELECT id FROM app_users WHERE id=? FOR UPDATE",Long.class,uid);Integer count=jdbc.queryForObject("SELECT COUNT(*) FROM personal_interview_sessions WHERE user_id=?",Integer.class,uid);if(count!=null&&count>=100)throw new IllegalArgumentException("You can save up to 100 interview sessions.");
        jdbc.update("INSERT INTO personal_interview_sessions(user_id,role_title,company_name,scheduled_at,interview_type,status,confidence_rating,outcome,topics_covered,preparation_notes,reflection_notes) VALUES(?,?,?,?,?,?,?,?,?,?,?)",uid,clean(r.roleTitle()),blank(r.companyName()),Timestamp.valueOf(r.scheduledAt()),r.interviewType(),r.status(),r.confidenceRating(),blank(r.outcome()),blank(r.topicsCovered()),blank(r.preparationNotes()),blank(r.reflectionNotes()));
        return find(jdbc.queryForObject("SELECT LAST_INSERT_ID()",Long.class),uid);}
    @Transactional public SessionDto update(long id,SessionRequest r){long uid=currentUser.requireUser().getId();int changed=jdbc.update("UPDATE personal_interview_sessions SET role_title=?,company_name=?,scheduled_at=?,interview_type=?,status=?,confidence_rating=?,outcome=?,topics_covered=?,preparation_notes=?,reflection_notes=?,updated_at=CURRENT_TIMESTAMP(6) WHERE id=? AND user_id=?",clean(r.roleTitle()),blank(r.companyName()),Timestamp.valueOf(r.scheduledAt()),r.interviewType(),r.status(),r.confidenceRating(),blank(r.outcome()),blank(r.topicsCovered()),blank(r.preparationNotes()),blank(r.reflectionNotes()),id,uid);if(changed==0)throw new EntityNotFoundException("Interview session not found.");return find(id,uid);}
    @Transactional public void delete(long id){int changed=jdbc.update("DELETE FROM personal_interview_sessions WHERE id=? AND user_id=?",id,currentUser.requireUser().getId());if(changed==0)throw new EntityNotFoundException("Interview session not found.");}
    private SessionDto find(Long id,long uid){return jdbc.query("SELECT * FROM personal_interview_sessions WHERE id=? AND user_id=?",MAPPER,id,uid).stream().findFirst().orElseThrow(()->new EntityNotFoundException("Interview session not found."));}
    private String clean(String s){return s.trim();} private String blank(String s){return s==null||s.isBlank()?null:s.trim();}
}
