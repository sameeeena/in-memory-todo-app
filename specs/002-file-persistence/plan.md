# Implementation Plan: JSON File Persistence

**Branch**: `002-file-persistence` | **Date**: 2025-12-27 | **Spec**: `specs/002-file-persistence/spec.md`
**Input**: Feature specification from `specs/002-file-persistence/spec.md`

## Summary
The "JSON File Persistence" feature will add a layer to the application that ensures task data is saved to a local `tasks.json` file whenever the state changes and loaded automatically upon application startup. This will be implemented by creating a `PersistenceManager` that handles the serialization of the `TodoList` state and integrating it into the main application loop while maintaining the "In-Memory Primary State" principle.

## Technical Context
**Language/Version**: Python 3.x
**Primary Dependencies**: Python Standard Library (`json`, `os`).
**Storage**: Local JSON file (`tasks.json`).
**Testing**: `pytest` (mocking file I/O).
**Target Platform**: Any system supporting Python 3.x.
**Project Type**: Single project (CLI application extension).
**Performance Goals**: File writes should be fast enough to not be noticeable in the CLI loop.
**Constraints**: Must preserve the next unique ID across restarts. Handle missing or corrupted files gracefully.

## Constitution Check
*   **I. In-Memory Primary State:** The `TodoList` remains the primary source of truth in memory. The JSON file is a secondary projection of that state.
*   **II. Interface-Logic Separation:** Persistence logic is separated into a new module, keeping `core.py` focused on task management logic.
*   **III. Spec-Driven Development:** This plan follows the SDD workflow.
*   **IV. Functional Core, Imperative Shell:** The `PersistenceManager` will reside in the imperative shell, handling side-effectful file operations.
*   **V. Type Safety & Clarity:** Type hints will be used for all serialization logic.
*   **VI. Minimal Dependency Footprint:** Uses only the Python Standard Library `json` module.

## Project Structure

### Documentation (this feature)

```text
specs/002-file-persistence/
├── plan.md              # This file
├── spec.md              # Completed specification
└── tasks.md             # To be created next
```

### Source Code (repository root)

```text
src/
├── main.py              # Updated to handle startup load
└── todo_app/
    ├── __init__.py
    ├── cli.py           # Updated to trigger saves after state-changing commands
    ├── core.py          # Updated to support initialization with existing tasks
    └── persistence.py   # NEW: Handles JSON file read/write
```

## Key Decisions and Rationale

1.  **JSON Schema:**
    *   **Decision:** Use a dictionary format: `{"next_id": int, "tasks": [{"id": int, "description": str, "completed": bool}, ...]}`.
    *   **Rationale:** Storing the `next_id` explicitly ensures that task IDs remain unique and sequential even if tasks are deleted from the end of the list before a restart.

2.  **Decoupled Persistence Module:**
    *   **Decision:** Create `src/todo_app/persistence.py` to contain the `PersistenceManager` class.
    *   **Rationale:** Keeps the core logic pure and makes it easier to swap persistence methods (e.g., to a database) in the future without touching `core.py`.

3.  **Synchronous Writes:**
    *   **Decision:** Perform a blocking file write after every successful modification operation in the CLI.
    *   **Rationale:** Given the small data volume (typically < 1000 tasks), synchronous writes are simple to implement and ensure no data loss without the complexity of an async background worker.

4.  **Error Handling for Corrupted Files:**
    *   **Decision:** If JSON parsing fails, log a warning to the user and start with an empty `TodoList`.
    *   **Rationale:** Prevents the application from crashing while informing the user that their data could not be recovered.

5.  **ID Preservation:**
    *   **Decision:** `TodoList` constructor will be updated to accept an optional starting `next_id` and initial tasks.
    *   **Rationale:** Allows the `PersistenceManager` to restore the exact state of the `TodoList` from the saved file.

## Testing Strategy
*   **Unit Tests:** Test `PersistenceManager` in isolation by mocking the `open` function and `json` module.
*   **Integration Tests:** Verify that adding a task via the CLI results in a write to the expected file path.
*   **Edge Case Tests:** Test behavior with missing files, empty files, and malformed JSON.
