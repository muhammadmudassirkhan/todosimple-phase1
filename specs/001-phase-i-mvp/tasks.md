# Tasks: Phase I - MVP (Python Only)

**Input**: Design documents from `/specs/001-phase-i-mvp/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/logic.md

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project directory structure `src/` and `tests/` per plan.md
- [X] T002 Configure `.gitignore` for Python development
- [X] T003 [P] Initialize pytest configuration in `pyproject.toml` or `pytest.ini`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Create `Task` entity class in `src/models.py` per data-model.md
- [X] T005 [P] Setup custom Domain Exceptions (e.g., TaskNotFoundError) in `src/manager.py`
- [X] T006 [P] Create `TaskManager` skeleton class in `src/manager.py` with in-memory list storage
- [X] T007 Initialize main execution loop and menu logic in `src/app.py` skeleton

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Add and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Allow users to create tasks and see them in a list during the session.

**Independent Test**: Add two tasks via CLI, select "View", and verify both appear with correct IDs.

### Implementation for User Story 1

- [X] T008 [US1] Implement `add_task` logic in `src/manager.py` (atomic ID increments)
- [X] T009 [US1] Implement `get_all_tasks` in `src/manager.py`
- [X] T010 [US1] Integrate "Add Task" menu option in `src/app.py`
- [X] T011 [US1] Integrate "View Tasks" menu option in `src/app.py`
- [X] T012 [P] [US1] Create unit tests for add/view logic in `tests/unit/test_manager.py`

**Checkpoint**: At this point, the application is a functional "Create/Read" MVP.

---

## Phase 4: User Story 2 - Task Completion and Updates (Priority: P2)

**Goal**: Allow users to toggle status and change task descriptions.

**Independent Test**: Use ID of an existing task to toggle status to "Complete" and update description.

### Implementation for User Story 2

- [X] T013 [US2] Implement `toggle_task_status` in `src/manager.py`
- [X] T014 [US2] Implement `update_task_description` in `src/manager.py`
- [X] T015 [US2] Integrate "Toggle Status" menu option in `src/app.py`
- [X] T016 [US2] Integrate "Update Task" menu option in `src/app.py`
- [X] T017 [P] [US2] Create unit tests for toggle/update logic in `tests/unit/test_manager.py`

**Checkpoint**: Core lifecycle management is now complete.

---

## Phase 5: User Story 3 - Delete Tasks (Priority: P3)

**Goal**: Allow users to remove tasks from the session memory.

**Independent Test**: Add a task, delete it by ID, and verify it no longer appears in "View".

### Implementation for User Story 3

- [X] T018 [US3] Implement `delete_task` in `src/manager.py`
- [X] T019 [US3] Integrate "Delete Task" menu option in `src/app.py`
- [X] T020 [P] [US3] Create unit tests for deletion logic in `tests/unit/test_manager.py`

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Input validation, error handling, and session exit flows.

- [X] T021 [P] Implement numeric input validation for menu choices in `src/app.py`
- [X] T022 Implement `ID` existence checks and error bridging in `src/app.py`
- [X] T023 Add "Exit" option with clear termination message in `src/app.py`
- [X] T024 Perform final manual validation against `quickstart.md` scenarios

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies.
- **Foundational (Phase 2)**: Depends on Setup.
- **User Stories (Phase 3+)**: All depend on Phase 2.
- **Polish (Phase 6)**: Final hardening after CRUD features.

### User Story Dependencies

- **US1 (P1)**: Independent after Phase 2.
- **US2 (P2)**: Depends on existence of tasks (US1), but logic is independent in `manager.py`.
- **US3 (P3)**: Depends on existence of tasks (US1).

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete T001-T007 (Setup & Foundation).
2. Complete T008-T012 (Add/View Features).
3. **Validate**: Run `src/app.py` and verify basic Add/View loop.

### Parallel Opportunities

- T002, T003 (Setup)
- T005, T006 (Foundation logic)
- T012, T017, T020 (Unit tests can be written alongside implementation)
