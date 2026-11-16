# Codivara Architecture

## System overview

```text
Browser (React + TypeScript :3000)
        |
        | same-origin /api/*
        v
Nginx frontend container
        |
        v
Spring Boot API (:8080)
   |       |        |
   |       |        +------ Kafka topic: atlas.quiz.completed
   |       |                         |
   |       |                         +--> Quiz event consumer
   |       |
   |       +--> Redis (catalog read cache)
   |
   +----------> MySQL 8.4 (system of record)
                    |
                    +--> Flyway migrations V1, V2, V3, V4
```

## Backend modules

- `auth`: registration, login, JWT issuance, current-user resolution, initial admin bootstrap.
- `catalog`: language, technology, and topic entities and read APIs.
- `question`: question content, filtering/search, and answer DTO mapping.
- `learning`: progress, bookmarks, quizzes, revision schedule, and quiz event publication.
- `admin`: writes to the dynamic knowledge catalogue and question publication state.
- `security`: JWT parsing/validation and request authentication.
- `config`: security and Kafka configuration.

The modules run in one Spring Boot process and share the relational database. They are separate code areas, not independently deployed services. This is deliberate for a first local installation; it avoids introducing distributed transactions and service-discovery complexity before there is a need.

## Extensible knowledge model

```text
Language 1 --- many Technology
Technology 1 --- many Topic
Topic 1 --- many Question
Question 1 --- many QuestionOption
User 1 --- many Bookmark / QuestionProgress / QuizAttempt
QuizAttempt 1 --- many QuizAttemptAnswer
QuizSession 1 --- many quiz session question IDs
```

Language names and technology types are database records, not Java enums. As a result, adding Python, Go, or another language is an admin content operation. A future integration that requires language-specific execution or tooling may need new code, but ordinary taxonomies, topics, explanations, and quiz content do not.

## Cache and event flow

- Catalog list endpoints use Spring's cache abstraction backed by Redis.
- Admin catalog writes evict affected catalog caches.
- Quiz sessions are bound to the authenticated user, expire after 60 minutes, and validate the exact question set issued by the server. Submission is single-use; the session row is loaded with a pessimistic write lock so simultaneous submit requests cannot both create attempts. Quiz results are persisted in MySQL and a `QuizCompletedEvent` is published to Kafka when Kafka integration is enabled.
- A Kafka consumer currently logs the event as a demonstrator of asynchronous consumption. It is a clear extension point for future analytics projections or notifications.

## Security boundaries

- `/api/auth/register` and `/api/auth/login` are public.
- Catalog and published-question read APIs are public.
- Learning APIs require a valid bearer token.
- Admin write APIs require the `ADMIN` role.
- Passwords are stored as BCrypt hashes. JWT tokens are signed with HS256 and checked for signature and expiry.

The Compose defaults are local-development credentials. Replace the administrator password and JWT secret before storing real data or deploying beyond localhost. Add HTTPS termination, secret management, backups, monitoring, abuse controls, and security review before a public production deployment.
