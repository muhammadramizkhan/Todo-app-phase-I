# Implementation Plan: Phase I - Core In-Memory Todo

**Branch**: `master` | **Date**: 2026-01-03 | **Spec**: [specs/phase-1-core/spec.md](specs/phase-1-core/spec.md)
**Input**: Feature specification from `/specs/phase-1-core/spec.md`

## Summary
Implementation of a single-user, in-memory Python console application. The application will use a menu-driven CLI to manage task lifecycles (CRUD) without external persistence, following the foundational phased approach of the project.

## Technical Context

**Language/Version**: Python 3.12+
**Primary Dependencies**: Standard Library only (no external dependencies)
**Storage**: In-memory `list` and `dict` structures
**Testing**: Manual CLI verification; potentially `unittest` for core logic
**Target Platform**: Any system with Python installed
**Project Type**: Single file / Mini-module
**Performance Goals**: Sub-millisecond response for all in-memory operations
**Constraints**: No databases, no file storage, no web frameworks, no external services
**Scale/Scope**: Single user, session-only storage

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

1. **SDD Mandatory**: Plan derived strictly from Phase I spec.
2. **No persistence**: Verified Python in-memory only.
3. **No future leaks**: No APIs/Auth/Web concepts.
4. **Clean Architecture**: Decoupling CLI menu logic from Todo management logic.

## Project Structure

### Documentation (this feature)

```text
specs/phase-1-core/
├── plan.md              # This file
├── research.md          # Implementation decisions
├── data-model.md        # Task structure
├── quickstart.md        # Run instructions
└── tasks.md             # Implementation tasks
```

### Source Code (repository root)

```text
src/
└── phase_1/
    ├── __init__.py
    ├── app.py           # CLI Loop and User Input
    └── todo_manager.py  # Data handling logic
```

**Structure Decision**: A small module `src/phase_1/` will contain two files to separate responsibilities: `todo_manager.py` for task logic and `app.py` for the CLI interface.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| None | N/A | N/A |
