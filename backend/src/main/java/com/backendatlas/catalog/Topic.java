package com.backendatlas.catalog;

import jakarta.persistence.*;

@Entity @Table(name = "topics")
public class Topic {
    @Id @GeneratedValue(strategy = GenerationType.IDENTITY) private Long id;
    @ManyToOne(fetch = FetchType.LAZY, optional = false) @JoinColumn(name = "technology_id", nullable = false) private Technology technology;
    @Column(nullable = false, length = 160) private String title;
    @Column(nullable = false, length = 180) private String slug;
    @Column(columnDefinition = "TEXT") private String description;
    @Column(nullable = false) private int sortOrder = 0;
    @Column(nullable = false) private boolean active = true;
    protected Topic() {}
    public Topic(Technology technology, String title, String slug, String description, int sortOrder) {
        this.technology=technology; this.title=title; this.slug=slug; this.description=description; this.sortOrder=sortOrder;
    }
    public Long getId(){return id;} public Technology getTechnology(){return technology;} public boolean isActive(){return active;} public String getTitle(){return title;}
    public String getSlug(){return slug;} public String getDescription(){return description;} public int getSortOrder(){return sortOrder;}
}
