# In-Memory Python Console Constitution

## Core Principles

### I. In-Memory Primary State
All application state must reside in memory during execution. Persistence should be treated as a secondary, decoupled concern. This ensures maximum performance and simplifies the testing of complex state transitions without side effects.

### II. Interface-Logic Separation
The core business logic (e.g., Todo management, Console command processing) must be completely decoupled from the I/O layer. The application should be executable as a library, a CLI, or an interactive REPL without modifying core logic.

### III. Spec-Driven Development (NON-NEGOTIABLE)
No feature implementation may begin without a completed `spec.md`, `plan.md`, and `tasks.md`. Every feature must follow the Red-Green-Refactor cycle. Tests are the primary documentation of behavior.

### IV. Functional Core, Imperative Shell
Strive for pure functions in the business logic layer. Manage side effects (CLI output, input handling) strictly within the outermost "shell" of the application.

### V. Type Safety & Clarity
Python type hints are mandatory for all function signatures and class members. Use descriptive naming over comments. Code must be self-documenting through its structure and types.

### VI. Minimal Dependency Footprint
Prefer the Python Standard Library. External dependencies must be justified via an ADR (Architectural Decision Record) and must not leak into the core domain logic.

## Technical Standards

### Testing
- **Unit Tests:** 100% coverage for core logic.
- **Integration Tests:** Required for CLI command flows and stateful transitions.
- **Mocks:** Use strictly for external I/O or time-dependent logic.

### Error Handling
- Use custom exception hierarchies for domain-specific errors.
- The UI/CLI layer is responsible for catching exceptions and presenting human-readable messages.
- Never swallow exceptions without logging or re-raising.

## Development Workflow

1. **Specify:** Define requirements in `specs/<feature>/spec.md`.
2. **Plan:** Architect the solution in `specs/<feature>/plan.md`.
3. **Task:** Break down into testable steps in `specs/<feature>/tasks.md`.
4. **Implement:** Follow the task list, creating a PHR (Prompt History Record) for each major turn.
5. **Verify:** Run the full test suite and linting before declaring a task complete.

## Governance
This constitution is the supreme authority for project standards. Any deviation must be documented in an ADR and approved. Versioning follows Semantic Versioning (SemVer).

**Version**: 1.0.0 | **Ratified**: 2025-12-27 | **Last Amended**: 2025-12-27
