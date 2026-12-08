package com.backendatlas.learning;

import com.backendatlas.auth.AppUser;
import com.backendatlas.auth.CurrentUserService;
import jakarta.persistence.EntityNotFoundException;
import com.backendatlas.catalog.Topic;
import com.backendatlas.catalog.TopicRepository;
import com.backendatlas.common.ApiDtos.*;
import com.backendatlas.question.*;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageRequest;
import org.springframework.data.domain.Sort;
import org.springframework.transaction.annotation.Transactional;
import java.time.LocalDateTime;
import java.time.Instant;
import java.util.*;

@Service
public class LearningService {
    private static final Logger log=LoggerFactory.getLogger(LearningService.class);
    private final CurrentUserService currentUser; private final QuestionRepository questions; private final TopicRepository topics;
    private final QuestionProgressRepository progress; private final BookmarkRepository bookmarks;
    private final QuizAttemptRepository attempts; private final QuizAttemptAnswerRepository answers;
    private final QuestionOptionRepository options; private final QuizEventPublisher eventPublisher;
    private final QuizSessionRepository quizSessions;
    private final StudyPlanService studyPlanService;

    public LearningService(CurrentUserService currentUser, QuestionRepository questions, TopicRepository topics,
                           QuestionProgressRepository progress, BookmarkRepository bookmarks, QuizAttemptRepository attempts,
                           QuizAttemptAnswerRepository answers, QuestionOptionRepository options, QuizEventPublisher eventPublisher,
                           QuizSessionRepository quizSessions, StudyPlanService studyPlanService){
        this.currentUser=currentUser;this.questions=questions;this.topics=topics;this.progress=progress;this.bookmarks=bookmarks;
        this.attempts=attempts;this.answers=answers;this.options=options;this.eventPublisher=eventPublisher;
        this.quizSessions=quizSessions;this.studyPlanService=studyPlanService;
    }

    @Transactional
    public void updateProgress(Long questionId, ProgressStatus status){
        // Lock the account row before looking up progress. This also serializes first writes
        // where no question_progress row exists yet and therefore cannot itself be locked.
        AppUser user=currentUser.requireUserForUpdate();
        Question question=questions.findPublicById(questionId).orElseThrow(()->new EntityNotFoundException("Question not found."));
        Optional<QuestionProgress> existing = progress.findByUser_IdAndQuestion_Id(user.getId(),questionId);
        int nextReviewCount = existing.map(QuestionProgress::getReviewCount).orElse(0) + 1;
        LocalDateTime now = LocalDateTime.now();
        LocalDateTime next = nextReview(status, nextReviewCount, now);
        QuestionProgress item=existing.orElseGet(()->new QuestionProgress(user,question,status));
        item.update(status,next,now);progress.save(item);
    }

    @Transactional(readOnly=true)
    public ProgressStatus progressStatus(Long questionId){
        Long userId=currentUser.requireUser().getId();
        questions.findPublicById(questionId)
                .orElseThrow(()->new EntityNotFoundException("Question not found."));
        return progress.findByUser_IdAndQuestion_Id(userId,questionId).map(QuestionProgress::getStatus).orElse(null);
    }

    @Transactional(readOnly=true)
    public List<QuestionDto> dueForReview(){
        AppUser user=currentUser.requireUser();
        List<QuestionProgress> due=progress.findDuePublicProgress(user.getId(),LocalDateTime.now());
        List<Long> questionIds=due.stream().map(item->item.getQuestion().getId()).distinct().toList();
        Set<Long> bookmarkedIds=questionIds.isEmpty()?Set.of():
                new HashSet<>(bookmarks.findQuestionIdsByUserIdAndQuestionIds(user.getId(),questionIds));
        return due.stream().map(item->QuestionMapper.toDto(item.getQuestion(),
                bookmarkedIds.contains(item.getQuestion().getId()),item.getStatus())).toList();
    }

    @Transactional(readOnly=true)
    public Page<QuestionDto> dueForReview(Long topicId,int page,int size){
        if(page<0) throw new org.springframework.web.server.ResponseStatusException(
                org.springframework.http.HttpStatus.BAD_REQUEST, "Page index must not be negative.");
        if(topicId!=null) topics.findPublicById(topicId)
                .orElseThrow(()->new EntityNotFoundException("Topic not found."));
        int safeSize=Math.max(1,Math.min(size,100));
        AppUser user=currentUser.requireUser();
        Page<QuestionProgress> due=progress.findDuePublicProgressPage(user.getId(),LocalDateTime.now(),
                topicId,PageRequest.of(page,safeSize));
        List<Long> questionIds=due.getContent().stream()
                .map(item->item.getQuestion().getId()).distinct().toList();
        Set<Long> bookmarkedIds=questionIds.isEmpty()?Set.of():
                new HashSet<>(bookmarks.findQuestionIdsByUserIdAndQuestionIds(user.getId(),questionIds));
        return due.map(item->QuestionMapper.toDto(item.getQuestion(),
                bookmarkedIds.contains(item.getQuestion().getId()),item.getStatus()));
    }

    @Transactional
    public void addBookmark(Long questionId){
        AppUser user=currentUser.requireUser();
        Question q=questions.findPublicById(questionId).orElseThrow(()->new EntityNotFoundException("Question not found."));
        // The unique (user_id, question_id) key is the concurrency boundary.
        // INSERT IGNORE makes repeated and simultaneous save requests idempotent.
        bookmarks.insertIfAbsent(user.getId(), questionId);
    }
    @Transactional
    public void removeBookmark(Long questionId){
        AppUser user=currentUser.requireUser();bookmarks.findByUser_IdAndQuestion_Id(user.getId(),questionId).ifPresent(bookmarks::delete);
    }
    @Transactional(readOnly=true)
    public List<QuestionDto> bookmarkedQuestions(){
        AppUser user=currentUser.requireUser();
        List<Bookmark> saved=bookmarks.findAllPublicByUserId(user.getId());
        Map<Long,ProgressStatus> statuses=bookmarkProgressStatuses(user.getId(),saved);
        return saved.stream().map(b->QuestionMapper.toDto(b.getQuestion(),true,
                statuses.get(b.getQuestion().getId()))).toList();
    }
    @Transactional(readOnly=true)
    public Page<QuestionDto> bookmarkedQuestions(int page, int size){
        if(page < 0) throw new org.springframework.web.server.ResponseStatusException(
                org.springframework.http.HttpStatus.BAD_REQUEST, "Page index must not be negative.");
        int safeSize=Math.max(1,Math.min(size,100));
        AppUser user=currentUser.requireUser();
        Page<Bookmark> result=bookmarks.findPublicPageByUserId(user.getId(),
                PageRequest.of(page,safeSize,Sort.by(Sort.Direction.DESC,"createdAt").and(Sort.by(Sort.Direction.DESC,"id"))));
        Map<Long,ProgressStatus> statuses=bookmarkProgressStatuses(user.getId(),result.getContent());
        return result.map(b->QuestionMapper.toDto(b.getQuestion(),true,statuses.get(b.getQuestion().getId())));
    }

    private Map<Long,ProgressStatus> bookmarkProgressStatuses(Long userId,List<Bookmark> saved){
        if(saved.isEmpty()) return Map.of();
        List<Long> questionIds=saved.stream().map(b->b.getQuestion().getId()).distinct().toList();
        Map<Long,ProgressStatus> statuses=new HashMap<>();
        for(QuestionProgress item:progress.findAllByUser_IdAndQuestion_IdIn(userId,questionIds)){
            statuses.put(item.getQuestion().getId(),item.getStatus());
        }
        return statuses;
    }

    @Transactional(readOnly=true)
    public DashboardSummary dashboard(){
        AppUser user=currentUser.requireUser();
        LocalDateTime now=LocalDateTime.now();
        Double average=attempts.averageScoreForUser(user.getId());
        return new DashboardSummary(questions.countPublic(),progress.countPublicProgressByStatus(user.getId(),ProgressStatus.GOT_IT),
                progress.countDuePublicProgress(user.getId(),now),bookmarks.countPublicByUserId(user.getId()),
                average==null?0:Math.round(average*10.0)/10.0,attempts.countByUser_Id(user.getId()));
    }
    @Transactional(readOnly=true)
    public ProgressSummary progressSummary(){
        Long id=currentUser.requireUser().getId();
        LocalDateTime now=LocalDateTime.now();
        return new ProgressSummary(progress.countPublicProgressByStatus(id,ProgressStatus.LEARNING),
                progress.countPublicProgressByStatus(id,ProgressStatus.REVIEW),
                progress.countPublicProgressByStatus(id,ProgressStatus.GOT_IT),
                progress.countDuePublicProgress(id,now));
    }
    @Transactional(readOnly=true)
    public List<AttemptDto> quizHistory(){
        return attempts.findTop12ByUser_IdOrderByCreatedAtDesc(currentUser.requireUser().getId()).stream()
                .map(a->new AttemptDto(a.getId(),a.getMode(),a.getTotalQuestions(),a.getCorrectAnswers(),a.getScorePercent(),a.getDurationSeconds(),a.getCreatedAt())).toList();
    }

    @Transactional
    public QuizStartResponse startQuiz(QuizStartRequest request){
        AppUser user=currentUser.requireUser();
        Topic topic=request.topicId()==null?null:topics.findPublicById(request.topicId())
                .orElseThrow(()->new EntityNotFoundException("Topic not found."));
        // Bound candidate hydration so quiz starts remain memory-safe as the question bank grows.
        // Shuffle the bounded candidate window before selecting the requested round size.
        PageRequest firstCandidatePage=PageRequest.of(0,500,Sort.by(Sort.Direction.ASC,"id"));
        Page<Question> candidatePage=topic==null
                ?questions.findPublicMcqCandidates(firstCandidatePage)
                :questions.findPublicMcqCandidatesByTopicId(topic.getId(),firstCandidatePage);
        // Select a bounded window across the full pool rather than permanently biasing
        // mixed/topic quizzes toward the first 500 database rows.
        if(candidatePage.getTotalPages()>1){
            // Choose a uniformly random candidate position, then load its bounded
            // 500-row window. This weights the shorter final page by its actual
            // population instead of giving it the same probability as a full page.
            long randomCandidate=java.util.concurrent.ThreadLocalRandom.current()
                    .nextLong(candidatePage.getTotalElements());
            int randomPage=(int)(randomCandidate/500L);
            if(randomPage!=0){
                PageRequest selectedPage=PageRequest.of(randomPage,500,Sort.by(Sort.Direction.ASC,"id"));
                candidatePage=topic==null
                        ?questions.findPublicMcqCandidates(selectedPage)
                        :questions.findPublicMcqCandidatesByTopicId(topic.getId(),selectedPage);
            }
        }
        List<Question> source=candidatePage.getContent();
        List<Question> pool=source.stream()
                .filter(q->"MCQ".equalsIgnoreCase(q.getQuestionType()) && q.getOptions().size()>=2
                        && q.getOptions().stream().filter(QuestionOption::isCorrect).count()==1)
                .collect(java.util.stream.Collectors.toCollection(ArrayList::new));
        Collections.shuffle(pool);
        List<Question> selectedQuestions=pool.stream().limit(request.limit()).toList();
        if(selectedQuestions.isEmpty())throw new IllegalArgumentException(topic==null?"No published multiple-choice questions are available yet.":"This topic does not have any published multiple-choice questions yet.");
        List<QuizQuestionDto> selected=selectedQuestions.stream().map(q->new QuizQuestionDto(q.getId(),q.getTitle(),q.getDifficulty(),
                q.getOptions().stream().map(o->new OptionDto(o.getId(),o.getOptionText(),o.getSortOrder())).toList())).toList();
        String sessionId=UUID.randomUUID().toString();
        List<Long> questionIds=selectedQuestions.stream().map(Question::getId).toList();
        quizSessions.save(new QuizSession(sessionId,user,topic,questionIds,LocalDateTime.now().plusMinutes(60)));
        return new QuizStartResponse(sessionId,topic==null?null:topic.getId(),topic==null?"Mixed Technology Round":topic.getTitle(),selected);
    }

    @Transactional
    public QuizSubmitResponse submitQuiz(QuizSubmitRequest request){
        AppUser user=currentUser.requireUser();
        QuizSession session=quizSessions.findByPublicIdAndUser_Id(request.sessionId(),user.getId())
                .orElseThrow(()->new EntityNotFoundException("Quiz session was not found for this account."));
        if(session.getSubmittedAt()!=null)throw new org.springframework.web.server.ResponseStatusException(
                org.springframework.http.HttpStatus.CONFLICT, "This quiz session has already been submitted.");
        if(!session.getExpiresAt().isAfter(LocalDateTime.now()))throw new org.springframework.web.server.ResponseStatusException(
                org.springframework.http.HttpStatus.GONE, "This quiz session has expired. Start a new round.");
        List<Long> sessionQuestionIds=session.getQuestionIds();
        if(sessionQuestionIds.isEmpty() || !new HashSet<>(sessionQuestionIds).equals(request.answers().keySet()))
            throw new IllegalArgumentException("Submitted answers do not match the questions issued for this quiz session.");

        Topic topic=session.getTopic();
        List<QuizResultItem> resultItems=new ArrayList<>();
        List<AnswerWork> work=new ArrayList<>();int correctCount=0;
        for(Long questionId:sessionQuestionIds){
            Question q=questions.findPublicById(questionId).orElseThrow(()->new EntityNotFoundException("A quiz question is no longer available."));
            if(!"MCQ".equalsIgnoreCase(q.getQuestionType()) || q.getOptions().size()<2)
                throw new IllegalArgumentException("A quiz question is no longer available for multiple-choice practice.");
            Long selectedOptionId=request.answers().get(questionId);
            QuestionOption selected=null;
            if(selectedOptionId!=null) selected=options.findByIdAndQuestion_Id(selectedOptionId,q.getId()).orElseThrow(()->new IllegalArgumentException("An answer option does not belong to its question."));
            List<QuestionOption> correctOptions=q.getOptions().stream()
                    .filter(QuestionOption::isCorrect).toList();
            if(correctOptions.size()!=1)
                throw new IllegalArgumentException("A quiz question must have exactly one correct answer option.");
            QuestionOption correct=correctOptions.get(0);
            boolean isCorrect=selected!=null && selected.getId().equals(correct.getId());
            if(isCorrect)correctCount++;
            resultItems.add(new QuizResultItem(q.getId(),q.getTitle(),selected==null?null:selected.getId(),selected==null?null:selected.getOptionText(),
                    correct==null?null:correct.getId(),correct==null?null:correct.getOptionText(),isCorrect));
            work.add(new AnswerWork(q,selected,isCorrect));
        }
        String mode=request.mode()==null?"QUIZ":request.mode().trim().toUpperCase(Locale.ROOT);
        if(!List.of("QUIZ","MOCK_INTERVIEW","PRACTICE").contains(mode))
            throw new IllegalArgumentException("Unsupported quiz mode.");
        LocalDateTime submittedAt = LocalDateTime.now();
        int durationSeconds = session.elapsedDurationSeconds(submittedAt);
        session.markSubmitted(submittedAt);
        QuizAttempt attempt=attempts.save(new QuizAttempt(user,topic,mode,work.size(),correctCount,durationSeconds));
        studyPlanService.recordQuiz(user.getId(), work.size(), durationSeconds);
        List<QuizAttemptAnswer> answerEntities=work.stream().map(w->new QuizAttemptAnswer(attempt,w.question(),w.selected(),w.correct())).toList();
        answers.saveAll(answerEntities);
        try { eventPublisher.publish(new QuizCompletedEvent(attempt.getId(),user.getId(),topic==null?null:topic.getId(),work.size(),correctCount,attempt.getScorePercent(),Instant.now())); }
        catch(Exception ex){log.warn("Quiz saved but event publication failed for attempt {}",attempt.getId(),ex);}
        return new QuizSubmitResponse(attempt.getId(),work.size(),correctCount,Math.round(attempt.getScorePercent()*10.0)/10.0,durationSeconds,resultItems);
    }

    private LocalDateTime nextReview(ProgressStatus status,int reviewCount,LocalDateTime now){
        return switch(status){
            case LEARNING -> now.plusHours(12);
            case REVIEW -> now.plusDays(1);
            case GOT_IT -> now.plusDays(new int[]{1,3,7,14,30}[Math.min(Math.max(reviewCount-1,0),4)]);
        };
    }
    private record AnswerWork(Question question,QuestionOption selected,boolean correct){}
}
