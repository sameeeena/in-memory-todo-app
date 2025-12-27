# Implementation Plan: Task Enhancements

**Branch**: `003-task-enhancements` | **Date**: 2025-12-27 | **Spec**: `specs/003-task-enhancements/spec.md`
**Input**: Feature specification from `specs/003-task-enhancements/spec.md`

## Summary
The "Task Enhancements" feature focuses on improving the utility and visual presentation of the todo application. This includes adding metadata to tasks (Priority and Due Date), providing advanced search and filtering capabilities, and upgrading the CLI output to use a rich, tabular format.

## Technical Context
**Language/Version**: Python 3.x
**Primary Dependencies**: `rich` (for CLI tables), `datetime` (for due dates), `enum` (for priorities).
**Storage**: Updated JSON schema in `tasks.json`.
**Testing**: `pytest` for unit and integration tests.
**Performance Goals**: Sub-10ms filtering for small to medium task lists.
**Constraints**: Maintain backward compatibility with existing `tasks.json` where possible (or handle migration).

## Constitution Check
*   **I. In-Memory Primary State:** Enhancements remain in memory; persistence updated accordingly.
*   **II. Interface-Logic Separation:** Filtering logic in `core.py`, table rendering in `cli.py`.
*   **III. Spec-Driven Development:** Following the SDD cycle.
*   **IV. Functional Core, Imperative Shell:** Core logic handles filtering; `rich` handled in the CLI shell.
*   **V. Type Safety & Clarity:** Enums and type hints used for new fields.
*   **VI. Minimal Dependency Footprint:** Adding `rich` as a justified external dependency for UI/UX.

## Project Structure

### Documentation (this feature)

```text
specs/003-task-enhancements/
├── plan.md              # This file
├── spec.md              # Completed specification
└── tasks.md             # To be created next
```

### Source Code Changes

```text
src/
└── todo_app/
    ├── cli.py           # Integrate rich, update command parsing for flags
    ├── core.py          # Update TodoItem (Priority, Due Date), add filtering/search
    └── persistence.py   # Update serialization for new fields
```

## Key Decisions and Rationale

1.  **Priority as an Enum:**
    *   **Decision:** Use `enum.Enum` for `Priority` (LOW, MEDIUM, HIGH).
    *   **Rationale:** Provides type safety and prevents arbitrary string values. Enables easier sorting and color mapping in the UI.

2.  **Date Handling:**
    *   **Decision:** Use `datetime.date` objects internally and ISO format (`YYYY-MM-DD`) for storage and CLI input.
    *   **Rationale:** ISO format is standard, easily parseable, and sortable.

3.  **Rich Library for UI:**
    *   **Decision:** Introduce the `rich` library.
    *   **Rationale:** Significantly reduces the boilerplate code required to create beautiful, responsive tables and colored output in the console.

4.  **CLI Flag Parsing:**
    *   **Decision:** Extend the custom parsing in `cli.py` to look for flags (e.g., `--priority`, `--due`) in the `args` list.
    *   **Rationale:** Provides a modern CLI experience while staying within the lightweight parsing strategy. If complexity grows, we may reconsider `argparse`.

5.  **Search Implementation:**
    *   **Decision:** Implement a `search` method in `TodoList` that uses case-insensitive substring matching on task descriptions.
    *   **Rationale:** Simple and effective for the targeted scale.

## Testing Strategy
*   **Unit Tests:**
    *   Verify `Priority` enum behavior.
    *   Test `TodoList.get_tasks()` with various filter combinations.
    *   Test `TodoList.search()` with different keywords.
    *   Test date parsing and validation.
*   **Integration Tests:**
    *   Verify `add` and `update` commands with flags.
    *   Verify `view` command with filter flags.
    *   Verify the table output (smoke test for `rich` integration).
*   **Persistence Tests:**
    *   Ensure new fields are correctly saved to and loaded from JSON.
    *   Verify that missing fields in older `tasks.json` files are handled with default values.
