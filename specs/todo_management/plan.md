# Implementation Plan: Basic Todo List Management

**Branch**: `main` | **Date**: 2025-12-27 | **Spec**: `todo-app/specs/todo_management/spec.md`
**Input**: Feature specification from `todo-app/specs/todo_management/spec.md`

## Summary
The "Basic Todo List Management" feature will provide a command-line interface for users to interact with an in-memory collection of todo items. It will support adding, viewing, updating, marking complete, and deleting tasks. The technical approach will involve a clear separation between the CLI handling and the core business logic, utilizing simple Python data structures for in-memory task storage.

## Technical Context
**Language/Version**: Python 3.x
**Primary Dependencies**: Python Standard Library (no external libraries for core logic).
**Storage**: In-memory Python data structures (e.g., dictionary for tasks, list for order).
**Testing**: `pytest` for unit and integration tests.
**Target Platform**: Any system supporting Python 3.x and a command-line interface.
**Project Type**: Single project (CLI application).
**Performance Goals**: Sub-second response time for all commands, minimal memory footprint.
**Constraints**: All data must reside in memory; no persistence.
**Scale/Scope**: Designed for individual user task management; not intended for high-volume or multi-user scenarios.

## Constitution Check
*   **I. In-Memory Primary State:** This plan explicitly adheres to storing all task state in memory.
*   **II. Interface-Logic Separation:** The plan proposes a distinct CLI layer and a core logic layer to ensure decoupling.
*   **III. Spec-Driven Development:** This plan is a direct outcome of the `spec.md` and will lead to `tasks.md`, following the SDD workflow.
*   **IV. Functional Core, Imperative Shell:** The core logic will strive for functional purity, with imperative aspects confined to the CLI interaction.
*   **V. Type Safety & Clarity:** Python type hints will be used throughout the implementation.
*   **VI. Minimal Dependency Footprint:** The plan prioritizes the Python Standard Library.

## Project Structure

### Documentation (this feature)

```text
specs/todo_management/
├── plan.md              # This file
├── spec.md              # Completed specification
└── tasks.md             # To be created next
```

### Source Code (repository root)

```text
src/
├── main.py              # Entry point for CLI application
└── todo_app/
    ├── __init__.py
    ├── cli.py           # Handles command parsing and output
    └── core.py          # Contains in-memory TodoList management logic
tests/
├── unit/
│   └── test_core.py     # Unit tests for todo_app/core.py
└── integration/
    └── test_cli.py      # Integration tests for todo_app/cli.py (command-line interaction)
```

**Structure Decision**: A single project structure is chosen, with a `src/todo_app` package to encapsulate the application's logic and a `tests/` directory mirroring the source structure for unit and integration tests. `main.py` will serve as the primary CLI entry point.

## Key Decisions and Rationale

1.  **In-Memory Data Store:**
    *   **Decision:** Use a Python dictionary (`dict[int, TodoItem]`) to store `TodoItem` objects, where keys are unique integer IDs. A counter will generate sequential IDs.
    *   **Rationale:** Directly fulfills the "in-memory" requirement. Dictionary provides efficient O(1) average time complexity for lookup, update, and deletion by ID. A simple counter ensures unique IDs without complex generation schemes.

2.  **`TodoItem` Data Model:**
    *   **Decision:** A simple Python class or `dataclass` to represent a todo item, containing `id` (int), `description` (str), and `completed` (bool).
    *   **Rationale:** Provides clear structure and type safety for each task, encapsulating its state. `dataclass` offers convenience.

3.  **Application Layers:**
    *   **Decision:** Separate `cli.py` for command-line interface logic (parsing, output formatting) and `core.py` for the central `TodoList` management logic.
    *   **Rationale:** Adheres to the "Interface-Logic Separation" principle. `core.py` can be tested independently of CLI, promoting reusability and testability. `cli.py` will depend on `core.py`.

4.  **CLI Command Handling:**
    *   **Decision:** Use basic string splitting and conditional logic in `cli.py` to parse commands and arguments.
    *   **Rationale:** Given the limited scope of 5 basic commands and simplicity, a lightweight approach is preferred over external CLI parsing libraries (e.g., `argparse`) for minimal dependency footprint. If commands become more complex, `argparse` can be introduced later.

5.  **Error Handling:**
    *   **Decision:** `core.py` functions will raise custom exceptions (e.g., `TaskNotFoundError`, `InvalidTaskIdError`) for domain-specific errors. `cli.py` will catch these exceptions and translate them into user-friendly error messages.
    *   **Rationale:** Decouples error logic from presentation. Custom exceptions provide clear error context within the core logic, while CLI ensures a consistent user experience.

6.  **Testing Strategy:**
    *   **Decision:** Implement unit tests for `todo_app/core.py` to cover all `TodoList` logic, and integration tests for `todo_app/cli.py` to verify end-to-end command execution and output.
    *   **Rationale:** Ensures robust core logic and verifies the user-facing command-line interface behaves as expected, adhering to the "Test-First" principle.

