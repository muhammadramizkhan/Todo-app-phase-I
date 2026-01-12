# Research: Phase I Core

## Decision: Simple In-Memory Storage
**Rationale**: Per Phase I requirements, no persistence is allowed. A standard Python dictionary will store tasks, with integer IDs as keys for O(1) lookups.
**Alternatives Considered**:
- SQLite (Rejected: violates "no database" constraint)
- JSON file (Rejected: violates "no files" constraint)

## Decision: Module-Based Structure
**Rationale**: Separating `todo_manager.py` (logic) from `app.py` (CLI) allows for cleaner architecture and independently testable business logic.
**Alternatives Considered**:
- Single file script (Rejected: poor separation of concerns)

## Decision: Exception-Based Validation
**Rationale**: Using custom or standard exceptions (e.g., `KeyError` or a custom `TaskNotFoundError`) for invalid IDs will centralize error reporting in the CLI layer.
**Alternatives Considered**:
- Return codes (Rejected: less idiomatic in Python)
