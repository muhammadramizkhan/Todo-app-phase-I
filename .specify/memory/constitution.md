# Evolution of Todo: Global Project Constitution

## 1. Core Principles

### I. Spec-Driven Development (SDD) (NON-NEGOTIABLE)
Spec-Driven Development is mandatory for all changes. No agent may write code or modify existing implementations without an approved feature specification, implementation plan, and task list.
**Cycle**: Constitution → Spec → Plan → Tasks → Implement.

### II. Agent Execution Boundaries
All coding activity must be performed by AI agents following the SDD workflow. Humans act as architects and tool-approvers. Agents must not "feature creep" or invent functionality beyond the explicitly approved specification.

### III. Refinement Mandate
Technical and business requirement refinements must occur at the specification level. If a task or plan is discovered to be deficient during implementation, the agent must stop, update the specification/plan, and then proceed with the revised tasks.

### IV. Phase Strictness
The project is divided into distinct phases (Phase I through Phase V). Each phase is strictly scoped. Features intended for future phases must never leak into earlier implementations. Architecture may evolve, but only through explicit updates to global and feature-specific plans.

### V. Clean Architecture & Separation of Concerns
Implementations must prioritize clean architecture, ensuring clear separation between business logic, data access, and transport layers. Services should remain stateless where applicable to facilitate cloud-native readiness.

## 2. Technology Constraints

### Backend Surface
- **Primary Language**: Python
- **API Framework**: FastAPI
- **ORM/Data Modeling**: SQLModel
- **Database**: Neon DB (PostgreSQL)

### Frontend Surface (Phase III+)
- **Framework**: Next.js
- **Styling**: Tailwind CSS

### Infrastructure & Integration (Phased Integration)
- **Agent Orchestration**: OpenAI Agents SDK, MCP
- **Containerization**: Docker, Kubernetes (Later Phases)
- **Message Bus**: Kafka (Later Phases)
- **Distributed Runtime**: Dapr (Later Phases)

## 3. Governance Rules

### Phase Scoping
1. **Phase I**: Core API & Basic CLI.
2. **Phase II**: Persistent Storage & Auth foundations.
3. **Phase III**: Next.js Frontend.
4. **Phase IV**: Distributed Events & Scalability.
5. **Phase V**: Advanced AI Agents & Agent-to-Agent communication.

### Implementation Protocol
- **Smallest Viable Diff**: Modifications must be targeted and efficient.
- **Verification**: Every task must have a corresponding test case or verification steps.
- **Documentation**: ADRs must be suggested for every architecturally significant decision.

## 4. Supreme Governance
This constitution acts as the supreme governing document for the "Evolution of Todo" project. It remains stable across all phases. Any amendments to these core rules require explicit re-ratification and documentation in the Prompt History Records.

**Version**: 1.0.0 | **Ratified**: 2026-01-03 | **Last Amended**: 2026-01-03
