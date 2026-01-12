# Feature Specification: Phase I - Core In-Memory Todo

**Feature Branch**: `phase-1-core`
**Created**: 2026-01-03
**Status**: Approved
**Input**: User description: "Phase I: In-memory Python console application, single user, no persistence beyond runtime."

## User Scenarios & Testing

### User Story 1 - Task Lifecycle Management (Priority: P1)

As a user, I want to create, view, update, and delete tasks in a menu-driven console interface so that I can manage my daily activities in a single session.

**Why this priority**: This is the core MVP functionality. Without the ability to create and view tasks, the application has no value.

**Independent Test**: Can be fully tested by starting the application, adding a task, viewing the list, updating the task title, and finally deleting it.

**Acceptance Scenarios**:

1. **Given** the application is running, **When** I choose "Add Task" and enter "Buy milk", **Then** the task should be stored and I should see a success message.
2. **Given** I have added a task, **When** I choose "View Tasks", **Then** I should see a list containing "Buy milk" with a status of "Incomplete" and a unique ID.
3. **Given** a task exists with ID 1, **When** I choose "Update Task", enter ID 1, and new title "Buy bread", **Then** the task title should be updated to "Buy bread".
4. **Given** a task exists with ID 1, **When** I choose "Delete Task" and enter ID 1, **Then** the task should be removed from the list.

---

### User Story 2 - Task Completion Status (Priority: P2)

As a user, I want to mark tasks as complete or incomplete so that I can track my progress.

**Why this priority**: Critical for progress tracking, which is the primary purpose of a todo list.

**Independent Test**: Can be tested by adding a task, marking it as complete, viewing it, then marking it incomplete and viewing it again.

**Acceptance Scenarios**:

1. **Given** an incomplete task exists, **When** I choose "Mark Complete" and enter the task ID, **Then** the task status should change to "Complete".
2. **Given** a complete task exists, **When** I choose "Mark Incomplete" and enter the task ID, **Then** the task status should change to "Incomplete".

---

### Edge Cases

- **Invalid ID**: What happens when a user attempts to update, delete, or toggle a task with an ID that does not exist? (The system must display an error message "Task ID not found").
- **Empty List**: How does the system handle "View Tasks" when no tasks have been added? (The system must display "No tasks found").
- **Empty Input**: How does the system handle an empty task title? (The system must display "Task title cannot be empty").

## Requirements

### Functional Requirements

- **FR-001**: System MUST provide a menu-driven CLI (e.g., 1. Add, 2. View, etc.).
- **FR-002**: System MUST store tasks in an in-memory data structure (e.g., a list or dictionary).
- **FR-003**: System MUST assign a unique numerical ID to each task automatically.
- **FR-004**: System MUST NOT persist data to disk, database, or external service.
- **FR-005**: System MUST validate that a task ID exists before attempting operations.

### Key Entities

- **Task**:
  - `id`: Unique integer.
  - `title`: String (non-empty).
  - `is_completed`: Boolean (defaults to False).

## Success Criteria

### Measurable Outcomes

- **SC-001**: User can perform any CRUD operation in fewer than 3 menu selections.
- **SC-002**: 100% of tasks are correctly removed from memory when the application terminates.
- **SC-003**: System provides clear feedback messages (Success/Error) for every user action.

## CLI Interaction Flow (Menu-based)

```text
--- TODO APP (Phase I) ---
1. View Tasks
2. Add Task
3. Update Task
4. Delete Task
5. Toggle Completion
6. Exit
Select an option:
```

## Governance & Constraints Compliance
- **Compliance**: This specification strictly adheres to the Global Constitution.
- **No Persistence**: All data is lost on exit.
- **No Future Leaks**: No mention of users, sharing, or APIs.
- **Simplified Backend**: Python-only logic.
