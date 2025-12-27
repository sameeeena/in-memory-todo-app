---
description: "Task list for Basic Todo List Management implementation"
---

# Tasks: Basic Todo List Management

**Input**: Design documents from `specs/todo_management/`
**Prerequisites**: plan.md (required), spec.md (required)

**Tests**: TDD approach requested in plan.md (tests before implementation).

**Organization**: Tasks are grouped by user story to enable independent implementation and testing.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure: src/todo_app, tests/unit, tests/integration
- [X] T002 Create src/todo_app/__init__.py and src/todo_app/cli.py
- [X] T003 Create src/todo_app/core.py and src/main.py
- [X] T004 [P] Configure pytest in pyproject.toml or requirements.txt (if needed)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure and base models

- [X] T005 Implement TodoItem dataclass and custom exceptions in src/todo_app/core.py
- [X] T006 Implement TodoList class skeleton with in-memory storage in src/todo_app/core.py
- [X] T007 Implement basic command parsing loop in src/main.py and src/todo_app/cli.py

**Checkpoint**: Foundation ready - user story implementation can begin

---

## Phase 3: User Story 1 - Add Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add tasks to the in-memory list.

**Independent Test**: Run `pytest tests/unit/test_core.py` and verify `add_task` works.

### Tests for User Story 1
- [X] T008 [P] [US1] Create unit tests for add_task in tests/unit/test_core.py

### Implementation for User Story 1
- [X] T009 [US1] Implement add_task method in src/todo_app/core.py
- [X] T010 [US1] Implement 'add' command handling in src/todo_app/cli.py

**Checkpoint**: User Story 1 fully functional

---

## Phase 4: User Story 2 - View Tasks (Priority: P1)

**Goal**: Display all tasks in a formatted list.

**Independent Test**: Run `pytest tests/unit/test_core.py` and verify `get_tasks` works.

### Tests for User Story 2
- [X] T011 [P] [US2] Create unit tests for get_tasks in tests/unit/test_core.py

### Implementation for User Story 2
- [X] T012 [US2] Implement get_tasks method in src/todo_app/core.py
- [X] T013 [US2] Implement 'view' command handling in src/todo_app/cli.py

**Checkpoint**: User Story 2 fully functional

---

## Phase 5: User Story 3 - Mark Task Complete (Priority: P1)

**Goal**: Allow users to mark a task as complete by ID.

**Independent Test**: Run `pytest tests/unit/test_core.py` and verify `mark_complete` works.

### Tests for User Story 3
- [X] T014 [P] [US3] Create unit tests for mark_complete in tests/unit/test_core.py

### Implementation for User Story 3
- [X] T015 [US3] Implement mark_complete method in src/todo_app/core.py
- [X] T016 [US3] Implement 'complete' command handling in src/todo_app/cli.py

**Checkpoint**: User Story 3 fully functional

---

## Phase 6: User Story 4 - Update Task (Priority: P2)

**Goal**: Update the description of an existing task by ID.

**Independent Test**: Run `pytest tests/unit/test_core.py` and verify `update_task` works.

### Tests for User Story 4
- [X] T017 [P] [US4] Create unit tests for update_task in tests/unit/test_core.py

### Implementation for User Story 4
- [X] T018 [US4] Implement update_task method in src/todo_app/core.py
- [X] T019 [US4] Implement 'update' command handling in src/todo_app/cli.py

**Checkpoint**: User Story 4 fully functional

---

## Phase 7: User Story 5 - Delete Task (Priority: P2)

**Goal**: Remove a task from the list by ID.

**Independent Test**: Run `pytest tests/unit/test_core.py` and verify `delete_task` works.

### Tests for User Story 5
- [X] T020 [P] [US5] Create unit tests for delete_task in tests/unit/test_core.py

### Implementation for User Story 5
- [X] T021 [US5] Implement delete_task method in src/todo_app/core.py
- [X] T022 [US5] Implement 'delete' command handling in src/todo_app/cli.py

**Checkpoint**: User Story 5 fully functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Final verification and integration testing

- [X] T023 [P] Create integration tests for CLI interaction in tests/integration/test_cli.py
- [X] T024 [P] Run all tests and ensure 100% pass rate
- [X] T025 [P] Add basic usage instructions to a README.md at repository root

---

## Dependencies & Execution Order

### Phase Dependencies
- **Setup (Phase 1)**: No dependencies.
- **Foundational (Phase 2)**: Depends on Phase 1.
- **User Stories (Phase 3-7)**: Depend on Phase 2.
- **Polish (Phase 8)**: Depends on all user stories.

### Parallel Opportunities
- Setup tasks T002-T004 can be somewhat parallelized, but sequential is safer for directory creation.
- Once Foundation is complete, User Stories can be implemented sequentially.
- Tests [P] can be written in parallel for different stories.

---

## Implementation Strategy
- **MVP First**: Complete Phase 1-3 to have a working "Add" functionality.
- **Incremental Delivery**: Add View, Complete, Update, and Delete one by one.
- **TDD**: Ensure tests are written and failing before implementation for each core method.
