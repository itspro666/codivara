package com.backendatlas.catalog;

import jakarta.persistence.*;
import java.time.LocalDateTime;

@Entity @Table(name = "languages")
public class Language {
    @Id @GeneratedValue(strategy = GenerationType.IDENTITY) private Long id;
    @Column(nullable = false, unique = true, length = 100) private String name;
    @Column(nullable = false, unique = true, length = 110) private String slug;
    @Column(columnDefinition = "TEXT") private String description;
    @Column(nullable = false) private boolean active = true;
    @Column(nullable = false) private LocalDateTime createdAt = LocalDateTime.now();
    protected Language() {}
    public Language(String name, String slug, String description) { this.name=name; this.slug=slug; this.description=description; }
    public Long getId(){return id;} public String getName(){return name;} public String getSlug(){return slug;}
    public String getDescription(){return description;} public boolean isActive(){return active;}
}
