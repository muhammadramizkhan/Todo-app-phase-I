---
id: 001
title: Create global project constitution
stage: constitution
date: 2026-01-03
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: User
command: /sp.constitution
labels: ["constitution", "governance", "evolution-of-todo"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
  - none
---

## Prompt

/sp.constitution Create a single global constitution for the entire "Evolution of Todo" project
covering Phase I through Phase V.

This constitution must define:

1. Spec-Driven Development as mandatory
   - No agent may write code without approved specs and tasks
   - All work must follow: Constitution ? Specs ? Plan ? Tasks ? Implement

2. Agent Behavior Rules
   - No manual coding by humans
   - No feature invention
   - No deviation from approved specifications
   - Refinement must occur at spec level, not code level

3. Phase Governance
   - Each phase is strictly scoped by its specification
   - Future-phase features must never leak into earlier phases
   - Architecture may evolve only through updated specs and plans

4. Technology Constraints
   - Python for backend
   - Next.js for frontend (later phases)
   - FastAPI, SQLModel, Neon DB
   - OpenAI Agents SDK, MCP
   - Docker, Kubernetes, Kafka, Dapr (later phases)

5. Quality Principles
   - Clean architecture
   - Stateless services where required
   - Clear separation of concerns
   - Cloud-native readiness

This constitution must remain stable across all phases
and act as the supreme governing document for all agents.

## Response snapshot

Created the global project constitution at `.specify/memory/constitution.md`. This document establishes Spec-Driven Development (SDD) as the mandatory workflow, defines agent execution boundaries, sets phase-based governance for Phase I-V, and specifies the core technology stack (Python, FastAPI, SQLModel, Neon DB, Next.js). It acts as the supreme governing document for all development activities.

## Outcome

- ✅ Impact: Established core governance and technology boundaries for the entire project life cycle.
- 🧪 Tests: n/a
- 📁 Files: Created `.specify/memory/constitution.md`
- 🔁 Next prompts: Proceed with Phase I feature specifications.
- 🧠 Reflection: The constitution provides a solid recursive framework for AI-led development.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): n/a
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
