# Tasks: Phase I - Core In-Memory Todo

**Input**: Design documents from `/specs/phase-1-core/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md

## Phase 1: Setup

- [X] T001 Create project structure `src/phase_1` and `tests/phase_1` per implementation plan.
- [X] T002 Initialize `src/phase_1/__init__.py`.

---

## Phase 2: Foundational

- [X] T003 [P] Implement `Task` data class in `src/phase_1/todo_manager.py` with fields: `id`, `title`, `is_completed`. (Ref: spec.md Key Entities)
- [X] T004 Implement `TodoManager` class in `src/phase_1/todo_manager.py` with in-memory storage (dict) and auto-incrementing ID. (Ref: plan.md Technical Context)

---

## Phase 3: User Story 1 - Task Lifecycle Management (P1) 🎯 MVP

**Goal**: Full CRUD in menu-driven console interface.
**Independent Test**: Add, View, Update, Delete via menu.

- [X] T005 [P] [US1] Implement `view_tasks` method in `TodoManager` to return all tasks. (Ref: spec.md US1)
- [X] T006 [P] [US1] Implement `add_task` method in `TodoManager` (validates title non-empty). (Ref: spec.md Edge Cases)
- [X] T007 [P] [US1] Implement `update_task` method in `TodoManager` (raises error if ID missing). (Ref: spec.md US1)
- [X] T008 [P] [US1] Implement `delete_task` method in `TodoManager` (raises error if ID missing). (Ref: spec.md US1)
- [X] T009 [US1] Create CLI loop in `src/phase_1/app.py` with menu options 1-6. (Ref: spec.md CLI Interaction Flow)
- [X] T010 [US1] Connect CLI "Add Task" to `TodoManager.add_task` with user input handling.
- [X] T011 [US1] Connect CLI "View Tasks" to `TodoManager.view_tasks` with formatting.
- [X] T012 [US1] Connect CLI "Update Task" to `TodoManager.update_task` with ID and title prompt.
- [X] T013 [US1] Connect CLI "Delete Task" to `TodoManager.delete_task` with ID prompt.

---

## Phase 4: User Story 2 - Task Completion Status (P2)

**Goal**: Mark tasks complete/incomplete.
**Independent Test**: Toggle status via menu and verify in View Tasks.

- [X] T014 [US2] Implement `toggle_task` method in `TodoManager` (negates `is_completed`). (Ref: spec.md US2)
- [X] T015 [US2] Connect CLI "Toggle Completion" to `TodoManager.toggle_task` with ID prompt.

---

## Phase 5: Polish & Error Handling

- [X] T016 [P] Add input validation to CLI (ensure ID prompts handle non-integer input gracefully). (Ref: spec.md Error Cases)
- [X] T017 Implement clear feedback messages for all CRUD operations in `app.py`. (Ref: spec.md SC-003)
- [X] T018 Run `quickstart.md` validation by executing the app manually.

---

## Dependencies & Execution Order

1. **Setup (Phase 1)**: Must complete first.
2. **Foundational (Phase 2)**: Defines the data structures used by all stories.
3. **User Story 1 (Phase 3)**: Core MVP loop.
4. **User Story 2 (Phase 4)**: Functional enhancement.
5. **Polish (Phase 5)**: UX and stability.
