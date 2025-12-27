---
description: "Task list for Task Enhancements implementation"
---

# Tasks: Task Enhancements

**Input**: Design documents from `specs/003-task-enhancements/`
**Prerequisites**: plan.md (required), spec.md (required)

**Tests**: TDD approach (tests before implementation).

**Organization**: Tasks are grouped by user story to enable independent implementation and testing.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and dependencies

- [X] T001 Install `rich` library and update `requirements.txt` and `pyproject.toml`
- [X] T002 [P] Create `tests/unit/test_enhancements.py` and `tests/integration/test_enhancements.py` skeletons

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Update core models and persistence to support new fields

- [X] T003 Implement `Priority` Enum in `src/todo_app/core.py`
- [X] T004 Update `TodoItem` dataclass to include `priority` and `due_date` in `src/todo_app/core.py`
- [X] T005 Update `PersistenceManager` in `src/todo_app/persistence.py` to handle `priority` and `due_date` serialization
- [X] T006 Update `TodoList` in `src/todo_app/core.py` to handle new fields during task creation and updates

**Checkpoint**: Foundation ready - new fields are supported and persisted

---

## Phase 3: User Story 1 & 2 - Priority and Deadlines (Priority: P1) 🎯 MVP

**Goal**: Support adding and viewing tasks with priority and due dates.

**Independent Test**: Add task with flags and verify they are stored and displayed.

### Tests for US1 & US2
- [X] T007 [P] [US1,US2] Create unit tests for priority and date validation in `tests/unit/test_enhancements.py`

### Implementation for US1 & US2
- [X] T008 [US1,US2] Update `TodoCLI.handle_add` and `handle_update` in `src/todo_app/cli.py` to parse `--priority` and `--due` flags
- [X] T009 [US1,US2] Update basic CLI output in `src/todo_app/cli.py` to show priority and due date (pre-Rich UI)

**Checkpoint**: Priorities and Deadlines functional in CLI

---

## Phase 4: User Story 2 - Search and Filter (Priority: P2)

**Goal**: Filter and search tasks.

**Independent Test**: Use `search` command and `--status/--priority` filters in `view`.

### Tests for User Story 3
- [X] T010 [P] [US3] Create unit tests for `TodoList.search` and filtering logic in `tests/unit/test_enhancements.py`

### Implementation for User Story 3
- [X] T011 [US3] Implement filtering logic in `TodoList.get_tasks` in `src/todo_app/core.py`
- [X] T012 [US3] Implement `TodoList.search` method in `src/todo_app/core.py`
- [X] T013 [US3] Add `search` command and update `view` flags in `src/todo_app/cli.py`

**Checkpoint**: Search and Filtering functional

---

## Phase 5: User Story 4 - Interactive Rich UI (Priority: P3)

**Goal**: Display tasks in a formatted table using `rich`.

**Independent Test**: Run `view` and verify the output is a color-coded table.

### Tests for User Story 4
- [X] T014 [P] [US4] Create smoke test for Rich UI table rendering in `tests/integration/test_enhancements.py`

### Implementation for User Story 4
- [X] T015 [US4] Implement `RichTableRenderer` (helper or method) in `src/todo_app/cli.py`
- [X] T016 [US4] Update `TodoCLI.handle_view` to use the new table renderer

**Checkpoint**: All enhancements complete with Rich UI

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final verification and documentation

- [X] T017 [P] Update `README.md` with new command flags and search documentation
- [X] T018 [P] Ensure backward compatibility for `tasks.json` files without new fields
- [X] T019 [P] Run all tests (unit and integration) to ensure 100% pass rate

---

## Dependencies & Execution Order

### Phase Dependencies
- **Setup (Phase 1)**: No dependencies.
- **Foundational (Phase 2)**: Depends on Phase 1.
- **US1 & US2 (Phase 3)**: Depend on Phase 2.
- **US3 (Phase 4)**: Depends on Phase 3.
- **US4 (Phase 5)**: Depends on Phase 4 (or can start after Phase 3).
- **Polish (Phase 6)**: Depends on all user stories.

### Parallel Opportunities
- Tests for different stories can be written in parallel.
- Persistence updates (T005) and core model updates (T003, T004) can be done in parallel.
