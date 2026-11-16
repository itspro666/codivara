package com.backendatlas.learning;

import com.backendatlas.auth.AppUser;
import com.backendatlas.question.Question;
import jakarta.persistence.*;
import java.time.LocalDateTime;

@Entity @Table(name="bookmarks", uniqueConstraints=@UniqueConstraint(name="uk_bookmark_user_question", columnNames={"user_id","question_id"}))
public class Bookmark {
    @Id @GeneratedValue(strategy=GenerationType.IDENTITY) private Long id;
    @ManyToOne(fetch=FetchType.LAZY, optional=false) @JoinColumn(name="user_id", nullable=false) private AppUser user;
    @ManyToOne(fetch=FetchType.LAZY, optional=false) @JoinColumn(name="question_id", nullable=false) private Question question;
    @Column(nullable=false) private LocalDateTime createdAt=LocalDateTime.now();
    protected Bookmark(){}
    public Bookmark(AppUser user, Question question){this.user=user;this.question=question;}
    public Question getQuestion(){return question;} public LocalDateTime getCreatedAt(){return createdAt;}
}
