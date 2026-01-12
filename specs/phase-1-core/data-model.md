# Data Model: Phase I Core

## Entities

### Task
Represents a single todo item in the system.

- **id** (int): A unique identifier for the task, automatically incremented.
- **title** (str): The descriptive text of the task. Must be non-empty.
- **is_completed** (bool): The status of the task. Defaults to `False`.

## State Transitions
- **Created**: Initial state with `is_completed=False`.
- **Toggled**: Changes `is_completed` from `False` to `True` or vice-versa.
- **Updated**: Changes the `title` field.
- **Deleted**: Removed from the in-memory store.

## Shared Structures
- **tasks_list**: A Python `list` containing `Task` objects (or dictionaries mapping fields).
- **id_counter**: An integer used to generate the next unique ID.
