---
description: "Task list for JSON File Persistence implementation"
---

# Tasks: JSON File Persistence

**Input**: Design documents from `specs/002-file-persistence/`
**Prerequisites**: plan.md (required), spec.md (required)

**Tests**: TDD approach (tests before implementation).

**Organization**: Tasks are grouped by user story to enable independent implementation and testing.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create `src/todo_app/persistence.py` skeleton

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure and base models

- [X] T002 Update `TodoList` constructor in `src/todo_app/core.py` to accept `initial_tasks` and `start_id`
- [X] T003 Implement `PersistenceManager` class skeleton with `save` and `load` methods in `src/todo_app/persistence.py`

**Checkpoint**: Foundation ready - user story implementation can begin

---

## Phase 3: User Story 1 - Automatic Task Persistence (Priority: P1) 🎯 MVP

**Goal**: Save tasks to `tasks.json` whenever the state changes.

**Independent Test**: Add a task via CLI and verify `tasks.json` is created with correct data.

### Tests for User Story 1
- [X] T004 [P] [US1] Create unit tests for `PersistenceManager.save` in `tests/unit/test_persistence.py`

### Implementation for User Story 1
- [X] T005 [US1] Implement `PersistenceManager.save` logic in `src/todo_app/persistence.py`
- [X] T006 [US1] Update `TodoCLI` in `src/todo_app/cli.py` to call `persistence_manager.save()` after add, complete, update, and delete operations

**Checkpoint**: User Story 1 functional (Saving works)

---

## Phase 4: User Story 2 - Load Tasks on Startup (Priority: P1)

**Goal**: Load tasks from `tasks.json` when the application starts.

**Independent Test**: Start the app with an existing `tasks.json` and verify `view` shows the saved tasks.

### Tests for User Story 2
- [X] T007 [P] [US2] Create unit tests for `PersistenceManager.load` in `tests/unit/test_persistence.py`

### Implementation for User Story 2
- [X] T008 [US2] Implement `PersistenceManager.load` logic in `src/todo_app/persistence.py`
- [X] T009 [US2] Update `main.py` to load tasks using `PersistenceManager` before starting the CLI loop

**Checkpoint**: User Story 2 functional (Loading works)

---

## Phase 5: Polish & Cross-Cutting Concerns

**Purpose**: Final verification and edge case handling

- [X] T010 [P] Create integration test for end-to-end persistence in `tests/integration/test_persistence.py`
- [X] T011 [P] Handle JSON corruption edge case in `PersistenceManager.load` in `src/todo_app/persistence.py`
- [X] T012 [P] Update `README.md` with file persistence details

---

## Dependencies & Execution Order

### Phase Dependencies
- **Setup (Phase 1)**: No dependencies.
- **Foundational (Phase 2)**: Depends on Phase 1.
- **User Stories (Phase 3-4)**: Depend on Phase 2.
- **Polish (Phase 5)**: Depends on all user stories.

### Parallel Opportunities
- Tests for US1 and US2 can be written in parallel.
- Polish tasks T011 and T012 can be done in parallel.

---

## Implementation Strategy
- **TDD**: Write tests for `PersistenceManager` methods first.
- **Incremental**: Verify that the app can save tasks first, then implement the loading logic.
