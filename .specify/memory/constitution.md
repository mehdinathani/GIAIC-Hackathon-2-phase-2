<!--
  Sync Impact Report
  ==================
  Version change: 0.0.0 → 1.0.0 (initial ratification)

  Modified principles: N/A (new constitution)

  Added sections:
    - Core Principles (I-VII)
    - Technology Stack
    - Development Workflow
    - Governance

  Removed sections: N/A

  Templates requiring updates:
    - .specify/templates/plan-template.md: ✅ Constitution Check section exists
    - .specify/templates/spec-template.md: ✅ No changes required
    - .specify/templates/tasks-template.md: ✅ No changes required

  Follow-up TODOs: None
-->

# Todo Evolution Constitution

## Core Principles

### I. Library-First Architecture

All business logic MUST be implemented in standalone service modules that are:
- Self-contained with no UI dependencies
- Independently testable without external services
- Documented with clear input/output contracts

**Rationale**: Enables code reuse across CLI, API, and future interfaces while maintaining testability.

### II. Multi-Interface Support

The application MUST support multiple access patterns:
- **CLI Interface**: Text in/out protocol via stdin/args → stdout, errors → stderr
- **REST API**: JSON request/response for web and mobile clients
- **Interactive Mode**: Menu-driven terminal interface for user convenience

**Rationale**: Different users prefer different interaction patterns; the library-first approach enables this flexibility.

### III. Test-First Development (NON-NEGOTIABLE)

All features MUST follow TDD discipline:
- Tests written before implementation
- Red-Green-Refactor cycle strictly enforced
- Minimum 80% code coverage for business logic
- Integration tests for all API endpoints and CLI commands

**Rationale**: Prevents regressions, documents expected behavior, and enables confident refactoring.

### IV. Persistence with SQLModel + Neon PostgreSQL

All persistent data MUST use:
- **SQLModel** for database schema definitions and ORM operations
- **Neon PostgreSQL** as the production database
- **Async database connections** for API performance
- **Atomic transactions** for data integrity

**Rationale**: SQLModel provides type safety with Pydantic integration; Neon offers serverless PostgreSQL with branching for development.

### V. Authentication & Multi-Tenancy

Every authenticated endpoint MUST enforce:
- **Better Auth** for frontend session management
- **JWT Verification** for backend API authentication
- **User isolation**: Every database query MUST filter by `user_id`
- **No data leakage**: Users MUST NOT access other users' data under any circumstances

**Rationale**: Security and privacy are non-negotiable; multi-tenant isolation prevents data breaches.

### VI. Observability & Error Handling

All services MUST implement:
- Structured logging with correlation IDs
- Clear error messages with actionable guidance
- Graceful degradation when external services fail
- Health check endpoints for monitoring

**Rationale**: Production systems require visibility into behavior and failures.

### VII. Simplicity & YAGNI

Development MUST follow:
- Start with the simplest solution that works
- No speculative features or premature abstractions
- Complexity MUST be justified with documented rationale
- Maximum 3 architectural layers (API → Service → Repository)

**Rationale**: Complexity is the enemy of reliability; every abstraction has a maintenance cost.

## Technology Stack

### Backend (Python)

| Component | Technology | Version |
|-----------|------------|---------|
| Runtime | Python | 3.14+ |
| Framework | FastAPI | Latest |
| ORM | SQLModel | Latest |
| Database | Neon PostgreSQL | Serverless |
| Validation | Pydantic | v2+ |
| CLI | Typer + Rich | Latest |
| Testing | Pytest | Latest |
| Auth | JWT (PyJWT) | Latest |

### Frontend (TypeScript)

| Component | Technology | Version |
|-----------|------------|---------|
| Runtime | Node.js | 20+ LTS |
| Framework | Next.js | 14+ (App Router) |
| Auth | Better Auth | Latest |
| Styling | Tailwind CSS | Latest |
| State | React Query | Latest |
| Testing | Vitest + Playwright | Latest |

### Infrastructure

| Component | Technology |
|-----------|------------|
| Database | Neon PostgreSQL |
| Deployment | Vercel (Frontend) + Railway/Fly.io (Backend) |
| CI/CD | GitHub Actions |

## Development Workflow

### Branch Strategy

- `main`: Production-ready code only
- `develop`: Integration branch for features
- `###-feature-name`: Feature branches (e.g., `004-user-auth`)

### Code Review Requirements

- All PRs MUST pass CI checks (tests, lint, type check)
- All PRs MUST be reviewed by at least one team member
- Constitution compliance MUST be verified before merge

### Quality Gates

1. **Pre-commit**: Formatting, linting, type checking
2. **CI Pipeline**: All tests pass, coverage thresholds met
3. **PR Review**: Code quality, constitution compliance
4. **Post-merge**: Smoke tests on staging environment

## Governance

### Amendment Process

1. Propose change with rationale and impact analysis
2. Document in ADR (Architecture Decision Record) if significant
3. Update constitution with version bump
4. Propagate changes to affected templates and documentation
5. Commit with message: `docs: amend constitution to vX.Y.Z`

### Version Policy

- **MAJOR**: Breaking changes to principles or governance
- **MINOR**: New principles or significant expansions
- **PATCH**: Clarifications and non-semantic refinements

### Compliance

- All PRs MUST verify alignment with constitution principles
- Violations MUST be documented in Complexity Tracking section of plan.md
- Runtime guidance available in `CLAUDE.md` for AI-assisted development

**Version**: 1.0.0 | **Ratified**: 2026-02-05 | **Last Amended**: 2026-02-05
