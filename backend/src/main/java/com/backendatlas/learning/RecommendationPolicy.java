package com.backendatlas.learning;

/** Explainable, deterministic prioritisation rules for learner recommendations. */
final class RecommendationPolicy {
    private RecommendationPolicy() {}

    static Decision decide(int questionCount, int mastered, int learning, int review,
                           int due, int attempted, double accuracy) {
        if (questionCount <= 0) return null;
        if (due > 0) {
            return new Decision("REVIEW_DUE", "Clear your revision queue",
                    due + (due == 1 ? " question is" : " questions are") + " due for review in this topic.",
                    "Review questions", 200 + Math.min(due, 20));
        }
        if (attempted >= 3 && accuracy < 70.0) {
            return new Decision("NEEDS_PRACTICE", "Strengthen this topic",
                    "Your quiz accuracy is " + Math.round(accuracy) + "% across " + attempted
                            + " attempted questions. Revisit the explanations, then try another round.",
                    "Practice this topic", 100 + (int) Math.ceil(70.0 - accuracy));
        }
        if (learning > 0 || review > 0) {
            int inProgress = learning + review;
            return new Decision("CONTINUE_LEARNING", "Continue where you left off",
                    inProgress + (inProgress == 1 ? " question is" : " questions are")
                            + " marked for continued learning or review.",
                    "Continue learning", 80 + Math.min(inProgress, 15));
        }
        if (attempted > 0 && accuracy < 75.0) {
            return new Decision("BUILD_CONFIDENCE", "Build confidence with another round",
                    "Your current quiz accuracy is " + Math.round(accuracy)
                            + "%. One more focused round will give a clearer signal and reinforce recall.",
                    "Practice this topic", 65);
        }
        if (mastered > 0 && mastered < questionCount) {
            return new Decision("CONTINUE_LEARNING", "Build on your progress",
                    "You have marked " + mastered + " of " + questionCount
                            + " questions as mastered. Continue with the remaining concepts.",
                    "Continue learning", 78);
        }
        if (attempted > 0 && mastered < questionCount) {
            return new Decision("CONTINUE_LEARNING", "Turn practice into mastery",
                    "You have attempted " + attempted
                            + " quiz questions here. Review the explanations and mark concepts you can confidently explain.",
                    "Continue learning", 72);
        }
        if (mastered < questionCount) {
            return new Decision("START_TOPIC", "Explore a new topic",
                    "You have not started tracking mastery in this topic. Begin with the fundamentals.",
                    "Explore questions", 55);
        }
        return null;
    }

    record Decision(String focus, String headline, String reason, String actionLabel, int priority) {}
}
