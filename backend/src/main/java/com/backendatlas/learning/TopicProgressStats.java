package com.backendatlas.learning;

public interface TopicProgressStats {
    Long getTopicId();
    ProgressStatus getProgressStatus();
    Long getProgressCount();
    Long getDueCount();
}
