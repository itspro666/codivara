package com.backendatlas.dsa;
import com.backendatlas.auth.AppUser;
import com.backendatlas.auth.CurrentUserService;
import com.fasterxml.jackson.core.JsonProcessingException;
import com.fasterxml.jackson.databind.ObjectMapper;
import org.springframework.http.HttpStatus;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import org.springframework.web.server.ResponseStatusException;
import java.util.List;
import java.util.Map;
import java.util.Set;
@Service
public class DsaProblemAuthoringService {
 private static final Set<String> LANGUAGES=Set.of("java","python","cpp","javascript");
 private static final Set<String> DIFFICULTIES=Set.of("EASY","MEDIUM","HARD");
 private final JdbcTemplate jdbc; private final CurrentUserService currentUser; private final ObjectMapper mapper;
 public DsaProblemAuthoringService(JdbcTemplate jdbc,CurrentUserService currentUser,ObjectMapper mapper){this.jdbc=jdbc;this.currentUser=currentUser;this.mapper=mapper;}
 @Transactional public Map<String,Object> createDraft(long reviewId){
  AppUser actor=currentUser.requireUser();
  List<Map<String,Object>> rows=jdbc.queryForList("SELECT id,candidate_key AS candidateKey,candidate_title AS title,candidate_topic_slug AS topicSlug,candidate_difficulty AS difficulty,candidate_rights_status AS rightsStatus,match_reason AS matchReason,matched_exercise_id AS matchedExerciseId,review_status AS reviewStatus FROM dsa_problem_duplicate_reviews WHERE id=? FOR UPDATE",reviewId);
  if(rows.isEmpty())throw new ResponseStatusException(HttpStatus.NOT_FOUND,"Intake candidate not found.");
  Map<String,Object> c=rows.getFirst();
  if(!"DISTINCT".equals(c.get("reviewStatus")))conflict("Only human-reviewed DISTINCT candidates can enter authoring.");
  if(!"NO_MATCH".equals(c.get("matchReason"))||c.get("matchedExerciseId")!=null)conflict("A possible duplicate cannot enter authoring.");
  String rights=String.valueOf(c.get("rightsStatus"));
  if(!Set.of("LICENSED","PERMISSIONED","USER_OWNED").contains(rights))throw new ResponseStatusException(HttpStatus.FORBIDDEN,"Authoring requires cleared content rights; LINK_ONLY is not sufficient.");
  Integer existing=jdbc.queryForObject("SELECT COUNT(*) FROM dsa_problem_authoring_drafts WHERE duplicate_review_id=?",Integer.class,reviewId);
  if(existing!=null&&existing>0)conflict("This reviewed candidate already has an authoring draft.");
  String difficulty=DIFFICULTIES.contains(c.get("difficulty"))?String.valueOf(c.get("difficulty")):"MEDIUM";
  jdbc.update("INSERT INTO dsa_problem_authoring_drafts(duplicate_review_id,candidate_key,title,topic_slug,difficulty,rights_status,statement_markdown,constraints_json,examples_json,hints_json,editorial_markdown,starter_code_json,reference_solutions_json,testcase_suites_json,tags_json,created_by) VALUES(?,?,?,?,?,?,'',JSON_ARRAY(),JSON_ARRAY(),JSON_ARRAY(),' ',JSON_OBJECT(),JSON_OBJECT(),JSON_OBJECT(),JSON_ARRAY(),?)",reviewId,c.get("candidateKey"),c.get("title"),c.get("topicSlug"),difficulty,rights,actor.getId());
  return getDraft(jdbc.queryForObject("SELECT LAST_INSERT_ID()",Long.class));
 }
 @Transactional public Map<String,Object> saveContent(long id,ContentRequest r){
  currentUser.requireUser();lock(id);String title=req(r.title(),240,"title"),statement=req(r.statementMarkdown(),30000,"statementMarkdown"),editorial=req(r.editorialMarkdown(),30000,"editorialMarkdown");
  if(!DIFFICULTIES.contains(r.difficulty()))bad("Difficulty must be EASY, MEDIUM, or HARD.");
  if(r.constraints()==null||r.constraints().isEmpty()||r.constraints().size()>30)bad("Provide 1–30 constraints.");
  for(Map<String,String> item:r.constraints())if(item==null||item.values().stream().anyMatch(v->v==null||v.isBlank()||v.length()>1000))bad("Each constraint must contain non-empty text of at most 1,000 characters.");
  if(r.examples()==null||r.examples().size()<2||r.examples().size()>8)bad("Provide 2–8 examples.");
  for(Map<String,String> item:r.examples())if(item==null||!Set.of("input","output").stream().allMatch(k->item.get(k)!=null&&!item.get(k).isBlank())||item.values().stream().anyMatch(v->v==null||v.length()>5000))bad("Each example needs input and output and must stay within 5,000 characters per field.");
  if(r.hints()==null||r.hints().isEmpty()||r.hints().size()>5||r.hints().stream().anyMatch(h->h==null||h.isBlank()||h.length()>2000))bad("Provide 1–5 non-empty progressive hints (2,000 characters maximum each).");
  if(r.tags()==null||r.tags().isEmpty()||r.tags().size()>20||r.tags().stream().anyMatch(t->t==null||t.isBlank()||t.length()>40))bad("Provide 1–20 non-empty tags (40 characters maximum each).");
  langMap(r.starterCode(),"starter code");langMap(r.referenceSolutions(),"reference solutions");langMap(r.testcaseSuites(),"testcase suites");
  jdbc.update("UPDATE dsa_problem_authoring_drafts SET title=?,difficulty=?,statement_markdown=?,constraints_json=?,examples_json=?,hints_json=?,editorial_markdown=?,starter_code_json=?,reference_solutions_json=?,testcase_suites_json=?,tags_json=?,authoring_status='DRAFT',content_review_notes=NULL,content_reviewed_by=NULL,content_reviewed_at=NULL,test_review_notes=NULL,tests_verified_by=NULL,tests_verified_at=NULL,approved_by=NULL,approved_at=NULL WHERE id=?",title,r.difficulty(),statement,json(r.constraints()),json(r.examples()),json(r.hints()),editorial,json(r.starterCode()),json(r.referenceSolutions()),json(r.testcaseSuites()),json(r.tags()),id);
  return getDraft(id);
 }
 @Transactional public Map<String,Object> review(long id,ReviewRequest r){
  AppUser reviewer=currentUser.requireUser();Map<String,Object>d=lock(id);String notes=req(r.notes(),2000,"notes");if(notes.length()<20)bad("Review notes must contain at least 20 characters.");
  if("CONTENT_REVIEWED".equals(r.decision())){if(!"DRAFT".equals(d.get("authoringStatus")))conflict("Content review requires DRAFT.");jdbc.update("UPDATE dsa_problem_authoring_drafts SET authoring_status='CONTENT_REVIEWED',content_review_notes=?,content_reviewed_by=?,content_reviewed_at=CURRENT_TIMESTAMP(6) WHERE id=?",notes,reviewer.getId(),id);}
  else if("TEST_VERIFIED".equals(r.decision())){if(!"CONTENT_REVIEWED".equals(d.get("authoringStatus")))conflict("Test verification requires content review.");jdbc.update("UPDATE dsa_problem_authoring_drafts SET authoring_status='TEST_VERIFIED',test_review_notes=?,tests_verified_by=?,tests_verified_at=CURRENT_TIMESTAMP(6) WHERE id=?",notes,reviewer.getId(),id);}
  else if("APPROVED".equals(r.decision())){if(!"TEST_VERIFIED".equals(d.get("authoringStatus")))conflict("Approval requires content review and verified tests.");jdbc.update("UPDATE dsa_problem_authoring_drafts SET authoring_status='APPROVED',approved_by=?,approved_at=CURRENT_TIMESTAMP(6) WHERE id=?",reviewer.getId(),id);}
  else bad("Decision must be CONTENT_REVIEWED, TEST_VERIFIED, or APPROVED.");return getDraft(id);
 }
 public List<Map<String,Object>> list(String status,int limit){currentUser.requireUser();int n=Math.max(1,Math.min(limit,200));String sql="SELECT id,title,topic_slug AS topicSlug,difficulty,rights_status AS rightsStatus,authoring_status AS authoringStatus,created_at AS createdAt,updated_at AS updatedAt FROM dsa_problem_authoring_drafts ";return status==null||status.isBlank()?jdbc.queryForList(sql+"ORDER BY updated_at DESC,id DESC LIMIT ?",n):jdbc.queryForList(sql+"WHERE authoring_status=? ORDER BY updated_at DESC,id DESC LIMIT ?",status.toUpperCase(),n);}
 public Map<String,Object> getDraft(long id){currentUser.requireUser();List<Map<String,Object>>r=jdbc.queryForList("SELECT id,duplicate_review_id AS duplicateReviewId,candidate_key AS candidateKey,title,topic_slug AS topicSlug,difficulty,rights_status AS rightsStatus,statement_markdown AS statementMarkdown,constraints_json AS constraints,examples_json AS examples,hints_json AS hints,editorial_markdown AS editorialMarkdown,starter_code_json AS starterCode,reference_solutions_json AS referenceSolutions,testcase_suites_json AS testcaseSuites,tags_json AS tags,authoring_status AS authoringStatus,content_review_notes AS contentReviewNotes,test_review_notes AS testReviewNotes,created_at AS createdAt,updated_at AS updatedAt FROM dsa_problem_authoring_drafts WHERE id=?",id);if(r.isEmpty())throw new ResponseStatusException(HttpStatus.NOT_FOUND,"Authoring draft not found.");Map<String,Object> result=r.getFirst();for(String key:List.of("constraints","examples","hints","starterCode","referenceSolutions","testcaseSuites","tags")){Object raw=result.get(key);if(raw instanceof byte[] bytes)raw=new String(bytes,java.nio.charset.StandardCharsets.UTF_8);if(raw instanceof String value){try{result.put(key,mapper.readValue(value,Object.class));}catch(JsonProcessingException e){throw new IllegalStateException("Stored authoring JSON is invalid: "+key,e);}}}return result;}
 private Map<String,Object> lock(long id){List<Map<String,Object>>r=jdbc.queryForList("SELECT id,authoring_status AS authoringStatus FROM dsa_problem_authoring_drafts WHERE id=? FOR UPDATE",id);if(r.isEmpty())throw new ResponseStatusException(HttpStatus.NOT_FOUND,"Authoring draft not found.");return r.getFirst();}
 private void langMap(Map<String,String>m,String label){if(m==null||!m.keySet().equals(LANGUAGES))bad("Provide exactly Java, Python, C++, and JavaScript "+label+".");for(String v:m.values())if(v==null||v.isBlank()||v.length()>30000)bad("Each "+label+" entry must be non-empty and at most 30,000 characters.");}
 private String json(Object v){try{return mapper.writeValueAsString(v);}catch(JsonProcessingException e){throw new IllegalArgumentException("Could not encode content.",e);}}
 private static String req(String v,int max,String f){String s=v==null?"":v.trim();if(s.isBlank()||s.length()>max)bad(f+" is required and must not exceed "+max+" characters.");return s;}
 private static void bad(String m){throw new ResponseStatusException(HttpStatus.BAD_REQUEST,m);}private static void conflict(String m){throw new ResponseStatusException(HttpStatus.CONFLICT,m);}
 public record ContentRequest(String title,String difficulty,String statementMarkdown,List<Map<String,String>>constraints,List<Map<String,String>>examples,List<String>hints,String editorialMarkdown,Map<String,String>starterCode,Map<String,String>referenceSolutions,Map<String,String>testcaseSuites,List<String>tags){}
 public record ReviewRequest(String decision,String notes){}
}