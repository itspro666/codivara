# Ruby fibers, threads and concurrency model — Ruby interview preparation

## What this topic assesses
A strong candidate explains the Ruby execution or object model, makes a sound design choice and reasons about edge cases. Answers should distinguish language behavior from CRuby implementation details, third-party gems and deployment configuration. State a version when a claim depends on it.

## Topic briefing
Ruby threads support concurrent execution and Fibers provide cooperative execution. CRuby’s Global VM Lock constrains simultaneous Ruby bytecode execution in one process, while threads can overlap blocking IO. Ractors provide isolated parallel execution with sharing constraints. Synchronization remains necessary for shared state.

## Example to explain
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

Explain the inputs, outputs, side effects, lookup or execution behavior and failure paths. State what the snippet does not prove; a short example is not production-ready merely because it runs once.

## Interview questions and rubric
### 1. What does the GVL mean for CPU and IO work?
**Strong answer:** Distinguish CRuby GVL effects on CPU-bound Ruby execution from IO concurrency; avoid generalizing CRuby behavior to JRuby or other implementations and propose a workload-specific benchmark.
### 2. How do Queue and Mutex differ?
**Strong answer:** Compare Queue as a thread-safe coordination/data-transfer abstraction with Mutex as a mutual-exclusion primitive protecting shared state; identify deadlock and race conditions.
### 3. How does a Fiber differ from Thread and Ractor?
**Strong answer:** Explain the scheduling and isolation roles of Fiber, Thread and Ractor, including version/implementation constraints and what state can be shared or transferred.

## Scenario prompts
1. Code passes locally but fails in CI. Compare interpreter, dependencies, environment and working directory.
2. A bug appears only for empty input or exceptional exit. Reproduce it and turn it into a regression test.
3. A concurrent application has a performance issue. Separate CPU work, blocking IO, synchronization contention and external latency.

## Common weak answers
- The GVL does not make multi-step shared-state operations logically atomic.
- Thread.kill is not a substitute for coordinated shutdown.
- Fibers are not parallel threads and Ractors cannot share arbitrary mutable objects.

## Model explanation
CRuby’s GVL generally limits simultaneous Ruby bytecode execution per process, but threads overlap IO. Queue coordinates producer-consumer handoff; Mutex protects critical sections. Fibers are cooperative; Ractors isolate state.

## Self-assessment rubric
- 0: Incorrect model or unsafe guidance.
- 1: Names an API but cannot explain its contract.
- 2: Explains normal behavior and one limitation.
- 3: Covers edge cases and a reproducible test.
- 4: Adds compatibility, security, observability and operational trade-offs.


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

These official pages are topic-level source candidates. Their presence does not establish that every claim has been independently checked against the exact section or version. Claim-level verification, licensing and editorial approval remain pending.

---
Status: DRAFT
Language: Ruby
Compatibility target: Ruby 3.3-compatible syntax and standard-library APIs; newer version features must be explicitly version-labelled
Local runtime: Ruby 3.3.8 CLI
Source review: TOPIC_SPECIFIC_OFFICIAL_SOURCE_LOCATIONS_MAPPED; CLAIM_LEVEL_REVIEW_PENDING
Claim-to-source review: PENDING_INDEPENDENT_CLAIM_TO_SOURCE_REVIEW
Editorial review: PENDING_INDEPENDENT_REVIEW
Licensing review: PENDING
Publication: NOT_PUBLISHED

