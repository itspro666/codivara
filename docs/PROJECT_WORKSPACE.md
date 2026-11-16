# Personal Project Workspace

The Project Workspace lets each signed-in learner track up to 30 portfolio projects and up to 100 milestones per project. It is a lightweight build log, not a public portfolio host or source-code repository.

## Learner capabilities

- Create, edit and delete projects with a title, technology stack, description, optional HTTP(S) repository URL, target date and status.
- Add, complete/reopen and remove milestones.
- View completion counts and a progress percentage. Projects with no milestones show 0% rather than dividing by zero.
- See aggregate project and completed-milestone counts.
- Open a repository link in a new tab with `noopener`/`noreferrer` protection.

## Account and data boundaries

Every project is owned by the authenticated `AppUser`. Reads and writes resolve the current account on the server; client-supplied user identifiers are never accepted. Milestone operations verify the project ID, milestone ID and owner together. Deleting an account cascades to its projects, and deleting a project cascades to its milestones. Request fields are bounded and repository URLs are restricted to HTTP(S). The backend enforces 30 projects per account and 100 milestones per project.

## Status values

`PLANNED`, `IN_PROGRESS`, `COMPLETED`, `ON_HOLD`.

## API

All routes require authentication:

| Method | Route | Purpose |
|---|---|---|
| GET | `/api/learning/projects` | List the current learner's projects |
| GET | `/api/learning/projects/summary` | Project and milestone totals |
| POST | `/api/learning/projects` | Create a project |
| PUT | `/api/learning/projects/{id}` | Update project details/status |
| DELETE | `/api/learning/projects/{id}` | Delete project and its milestones (204) |
| POST | `/api/learning/projects/{id}/milestones` | Add a milestone |
| PATCH | `/api/learning/projects/{id}/milestones/{milestoneId}` | Complete or reopen a milestone |
| DELETE | `/api/learning/projects/{id}/milestones/{milestoneId}` | Remove a milestone |

Project creation/update payload:

```json
{
  "title": "Inventory management API",
  "technology": "Java · Spring Boot · MySQL",
  "description": "REST API with authentication and stock tracking",
  "repositoryUrl": "https://github.com/example/inventory-api",
  "targetDate": "2026-12-15",
  "status": "IN_PROGRESS"
}
```

Milestone creation payload: `{"title":"Implement authentication","notes":"JWT access and refresh flow"}`. Completion payload: `{"completed":true}`.

## Database

V35 creates `learning_projects` and `learning_project_milestones` with InnoDB foreign keys, owner/date index, bounded text columns and status check constraint. It does not modify earlier migrations.

## Verification and release caveats

`python scripts/validate_project_workspace.py` checks the migration, ownership boundaries, validation, API routes, frontend flows and CI wiring. It is a static contract check, not a substitute for Maven/JUnit, MySQL 8.4/Flyway integration, browser E2E, accessibility or deployment verification. Those release gates remain outstanding until run in their real environments.
