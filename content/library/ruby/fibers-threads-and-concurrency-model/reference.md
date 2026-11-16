# Ruby fibers, threads and concurrency model — Ruby reference

## Learning objective
Ruby threads support concurrent execution and Fibers provide cooperative execution. CRuby’s Global VM Lock constrains simultaneous Ruby bytecode execution in one process, while threads can overlap blocking IO. Ractors provide isolated parallel execution with sharing constraints. Synchronization remains necessary for shared state.

## Learning model and scope
Ruby threads support concurrent execution and Fibers provide cooperative execution. CRuby’s Global VM Lock constrains simultaneous Ruby bytecode execution in one process, while threads can overlap blocking IO. Ractors provide isolated parallel execution with sharing constraints. Synchronization remains necessary for shared state.

This track uses Ruby 3.3-compatible syntax and standard-library APIs as its conservative local compatibility target. The available verification runtime is Ruby 3.3.8. This is not a claim that Ruby 3.3 is the newest supported or recommended production series. Teams should select a currently maintained patch release and evaluate upgrades against their application and gem support matrix. Ruby implementation details, especially concurrency behavior, must not be generalized to every Ruby implementation without checking the implementation documentation.

## Worked specimen
```ruby
require "thread"
queue = Queue.new
worker = Thread.new do
  3.times { |i| queue << "job-#{i}" }
  queue << :done
end
loop do
  item = queue.pop
  break if item == :done
  puts item
end
worker.join
```

The specimen isolates the topic’s core behavior. It is not a complete production system. Review each input, output, mutation, exception and dependency before extending it.

## Engineering and verification checklist
- Run shared-counter threads with and without Mutex to expose races.
- Test producer/consumer Queue shutdown, worker exceptions and join.
- Suspend and resume a Fiber to demonstrate cooperative scheduling.

## Common failure modes
- The GVL does not make multi-step shared-state operations logically atomic.
- Thread.kill is not a substitute for coordinated shutdown.
- Fibers are not parallel threads and Ractors cannot share arbitrary mutable objects.

## Source research

## Official source research
- [Thread](https://docs.ruby-lang.org/en/3.3/Thread.html) — Official documentation.
- [Fiber](https://docs.ruby-lang.org/en/3.3/Fiber.html) — Official documentation.
- [Queue](https://docs.ruby-lang.org/en/3.3/Thread/Queue.html) — Official documentation.
- [Ractor](https://docs.ruby-lang.org/en/3.3/Ractor.html) — Official documentation.

The V75 author-side review has mapped the central factual claims in all 180 reference topics to topic-specific source sections. Page-body evidence and version/edition caveats are recorded in the V75 review register; independent editorial review, licensing review and final approval remain pending.

---
Status: DRAFT
Language: Ruby
Compatibility target: Ruby 3.3-compatible syntax and standard-library APIs; newer version features must be explicitly version-labelled
Local runtime: Ruby 3.3.8 CLI
Source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
Claim-to-source review: AUTHOR_SIDE_CLAIM_TO_SOURCE_MAPPING_COMPLETE_V75; SOURCE_BODY_EVIDENCE_TRACKED_PER_URL; INDEPENDENT_EDITORIAL_REVIEW_PENDING
Editorial review: PENDING_INDEPENDENT_REVIEW
Licensing review: PENDING
Publication: NOT_PUBLISHED

## Review questions
1. What does the GVL mean for CPU and IO work?
2. How do Queue and Mutex differ?
3. How does a Fiber differ from Thread and Ractor?

## Model explanation
CRuby’s GVL generally limits simultaneous Ruby bytecode execution per process, but threads overlap IO. Queue coordinates producer-consumer handoff; Mutex protects critical sections. Fibers are cooperative; Ractors isolate state.
