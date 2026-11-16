package com.backendatlas.catalog;

import jakarta.persistence.*;

@Entity @Table(name = "technologies")
public class Technology {
    @Id @GeneratedValue(strategy = GenerationType.IDENTITY) private Long id;
    @ManyToOne(fetch = FetchType.LAZY, optional = false) @JoinColumn(name = "language_id", nullable = false) private Language language;
    @Column(nullable = false, length = 120) private String name;
    @Column(nullable = false, length = 140) private String slug;
    @Column(columnDefinition = "TEXT") private String description;
    @Column(nullable = false) private boolean active = true;
    protected Technology() {}
    public Technology(Language language, String name, String slug, String description) { this.language=language; this.name=name; this.slug=slug; this.description=description; }
    public Long getId(){return id;} public Language getLanguage(){return language;} public String getName(){return name;}
    public String getSlug(){return slug;} public String getDescription(){return description;} public boolean isActive(){return active;}
}
