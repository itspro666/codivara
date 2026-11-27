package com.backendatlas.learning;

import com.backendatlas.auth.AppUser;
import com.backendatlas.auth.CurrentUserService;
import com.backendatlas.catalog.Topic;
import com.backendatlas.catalog.TopicRepository;
import com.backendatlas.common.ApiDtos.*;
import com.backendatlas.question.*;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;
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
        AppUser user=currentUser.requireUser();
        Question question=questions.findByIdAndPublishedTrue(questionId).orElseThrow(()->new IllegalArgumentException("Question not found."));
        LocalDateTime next=nextReview(status,progress.findByUser_IdAndQuestion_Id(user.getId(),questionId).map(QuestionProgress::getReviewCount).orElse(0)+1);
        QuestionProgress item=progress.findByUser_IdAndQuestion_Id(user.getId(),questionId).orElseGet(()->new QuestionProgress(user,question,status));
        item.update(status,next);progress.save(item);
    }

    @Transactional(readOnly=true)
    public ProgressStatus progressStatus(Long questionId){
        Long userId=currentUser.requireUser().getId();
        questions.findByIdAndPublishedTrue(questionId)
                .orElseThrow(()->new IllegalArgumentException("Question not found."));
        return progress.findByUser_IdAndQuestion_Id(userId,questionId).map(QuestionProgress::getStatus).orElse(null);
    }

    @Transactional(readOnly=true)
    public List<QuestionDto> dueForReview(){
        AppUser user=currentUser.requireUser();
        return progress.findAllByUser_IdAndQuestion_PublishedTrueAndNextReviewAtLessThanEqualOrderByNextReviewAtAsc(user.getId(),LocalDateTime.now())
                .stream().map(p->QuestionMapper.toDto(p.getQuestion(),bookmarks.existsByUser_IdAndQuestion_Id(user.getId(),p.getQuestion().getId()),p.getStatus())).toList();
    }

    @Transactional
    public void addBookmark(Long questionId){
        AppUser user=currentUser.requireUser();
        Question q=questions.findByIdAndPublishedTrue(questionId).orElseThrow(()->new IllegalArgumentException("Question not found."));
        if(!bookmarks.existsByUser_IdAndQuestion_Id(user.getId(),questionId))bookmarks.save(new Bookmark(user,q));
    }
    @Transactional
    public void removeBookmark(Long questionId){
        AppUser user=currentUser.requireUser();bookmarks.findByUser_IdAndQuestion_Id(user.getId(),questionId).ifPresent(bookmarks::delete);
    }
    @Transactional(readOnly=true)
    public List<QuestionDto> bookmarkedQuestions(){
        AppUser user=currentUser.requireUser();
        return bookmarks.findAllByUser_IdAndQuestion_PublishedTrueOrderByCreatedAtDesc(user.getId()).stream()
                .map(b->QuestionMapper.toDto(b.getQuestion(),true,progress.findByUser_IdAndQuestion_Id(user.getId(),b.getQuestion().getId()).map(QuestionProgress::getStatus).orElse(null))).toList();
    }
    @Transactional(readOnly=true)
    public DashboardSummary dashboard(){
        AppUser user=currentUser.requireUser();
        long due=progress.findAllByUser_IdAndQuestion_PublishedTrueAndNextReviewAtLessThanEqualOrderByNextReviewAtAsc(user.getId(),LocalDateTime.now()).size();
        Double average=attempts.averageScoreForUser(user.getId());
        return new DashboardSummary(questions.countByPublishedTrue(),progress.countByUser_IdAndQuestion_PublishedTrueAndStatus(user.getId(),ProgressStatus.GOT_IT),
                due,bookmarks.findAllByUser_IdAndQuestion_PublishedTrueOrderByCreatedAtDesc(user.getId()).size(),average==null?0:Math.round(average*10.0)/10.0,attempts.countByUser_Id(user.getId()));
    }
    @Transactional(readOnly=true)
    public ProgressSummary progressSummary(){
        Long id=currentUser.requireUser().getId();
        long due=progress.findAllByUser_IdAndQuestion_PublishedTrueAndNextReviewAtLessThanEqualOrderByNextReviewAtAsc(id,LocalDateTime.now()).size();
        return new ProgressSummary(progress.countByUser_IdAndQuestion_PublishedTrueAndStatus(id,ProgressStatus.LEARNING),
                progress.countByUser_IdAndQuestion_PublishedTrueAndStatus(id,ProgressStatus.REVIEW),progress.countByUser_IdAndQuestion_PublishedTrueAndStatus(id,ProgressStatus.GOT_IT),due);
    }
    @Transactional(readOnly=true)
    public List<AttemptDto> quizHistory(){
        return attempts.findTop12ByUser_IdOrderByCreatedAtDesc(currentUser.requireUser().getId()).stream()
                .map(a->new AttemptDto(a.getId(),a.getMode(),a.getTotalQuestions(),a.getCorrectAnswers(),a.getScorePercent(),a.getDurationSeconds(),a.getCreatedAt())).toList();
    }

    @Transactional
    public QuizStartResponse startQuiz(QuizStartRequest request){
        AppUser user=currentUser.requireUser();
        Topic topic=request.topicId()==null?null:topics.findById(request.topicId()).orElseThrow(()->new IllegalArgumentException("Topic not found."));
        List<Question> source=topic==null?questions.findAllByPublishedTrue():questions.findAllByTopic_IdAndPublishedTrue(topic.getId());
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
                .orElseThrow(()->new IllegalArgumentException("Quiz session was not found for this account."));
        if(session.getSubmittedAt()!=null)throw new IllegalArgumentException("This quiz session has already been submitted.");
        if(!session.getExpiresAt().isAfter(LocalDateTime.now()))throw new IllegalArgumentException("This quiz session has expired. Start a new round.");
        List<Long> sessionQuestionIds=session.getQuestionIds();
        if(sessionQuestionIds.isEmpty() || !new HashSet<>(sessionQuestionIds).equals(request.answers().keySet()))
            throw new IllegalArgumentException("Submitted answers do not match the questions issued for this quiz session.");

        Topic topic=session.getTopic();
        List<QuizResultItem> resultItems=new ArrayList<>();
        List<AnswerWork> work=new ArrayList<>();int correctCount=0;
        for(Long questionId:sessionQuestionIds){
            Question q=questions.findByIdAndPublishedTrue(questionId).orElseThrow(()->new IllegalArgumentException("A quiz question is no longer available."));
            if(!"MCQ".equalsIgnoreCase(q.getQuestionType()) || q.getOptions().size()<2)
                throw new IllegalArgumentException("A quiz question is no longer available for multiple-choice practice.");
            Long selectedOptionId=request.answers().get(questionId);
            QuestionOption selected=null;
            if(selectedOptionId!=null) selected=options.findByIdAndQuestion_Id(selectedOptionId,q.getId()).orElseThrow(()->new IllegalArgumentException("An answer option does not belong to its question."));
            QuestionOption correct=q.getOptions().stream().filter(QuestionOption::isCorrect).findFirst().orElse(null);
            boolean isCorrect=selected!=null && correct!=null && selected.getId().equals(correct.getId());
            if(isCorrect)correctCount++;
            resultItems.add(new QuizResultItem(q.getId(),q.getTitle(),selected==null?null:selected.getId(),selected==null?null:selected.getOptionText(),
                    correct==null?null:correct.getId(),correct==null?null:correct.getOptionText(),isCorrect));
            work.add(new AnswerWork(q,selected,isCorrect));
        }
        String mode=request.mode()==null?"QUIZ":request.mode().trim().toUpperCase(Locale.ROOT);
        if(!List.of("QUIZ","MOCK_INTERVIEW","PRACTICE").contains(mode))mode="QUIZ";
        // Never trust a browser-provided duration for learning analytics or study-plan minutes.
        // Measure elapsed time from the persisted server-side session timestamps instead.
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

    private LocalDateTime nextReview(ProgressStatus status,int reviewCount){
        return switch(status){
            case LEARNING -> LocalDateTime.now().plusHours(12);
            case REVIEW -> LocalDateTime.now().plusDays(1);
            case GOT_IT -> LocalDateTime.now().plusDays(new int[]{1,3,7,14,30}[Math.min(Math.max(reviewCount-1,0),4)]);
        };
    }
    private record AnswerWork(Question question,QuestionOption selected,boolean correct){}
}
