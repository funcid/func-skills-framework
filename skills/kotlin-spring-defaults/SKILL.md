---
name: kotlin-spring-defaults
description: Applies the owner's default Kotlin/Spring backend conventions (modules, Liquibase, Redis, OpenAPI, tests). Use when creating or changing Kotlin Spring services, Gradle modules, API clients, or backend tests unless the repo already defines stricter local rules. Not for frontend, infra-only, or dependency-only bumps (use bump-dependencies for those).
---

# Kotlin / Spring defaults

Personal defaults for backend work. Prefer repo-local conventions when they conflict.

## Stack defaults

- Language: Kotlin
- Framework: Spring Boot (WebFlux when the service is reactive)
- Build: Gradle with version catalog (`libs.versions.toml`) when the repo has one
- DB migrations: Liquibase
- Cache / messaging patterns: Redis when the service already uses it
- API contracts: OpenAPI first when the project already generates clients/servers

## Module shape

- Keep domain logic out of controllers/routers
- Prefer small focused modules over a single fat service module
- Shared DTO/client code belongs in an explicit shared/API module, not copy-pasted

## Data and migrations

- Schema changes go through Liquibase changeSets — no silent manual schema drift
- Use Testcontainers (or the repo's existing test DB approach) for integration tests
- Don't invent a second persistence style next to an existing R2DBC/JDBC choice

## OpenAPI / clients

- If the repo generates Kotlin Spring interfaces or clients from OpenAPI, extend the spec first, then regenerate
- Don't hand-write duplicates of generated types

## Tests

- Unit-test domain/services; integration-test adapters and wiring
- Match existing test style (JUnit, MockK/Mockito, SpringBootTest) — don't introduce a parallel stack
- After structural dependency or module changes, run the relevant Gradle test tasks before claiming done

## Don't

- Rewrite architecture "for cleanliness" without an asked goal
- Expand this skill into frontend, infra-only, or non-JVM work
- Own version catalog / BOM / dependency bumps — that is `bump-dependencies`
