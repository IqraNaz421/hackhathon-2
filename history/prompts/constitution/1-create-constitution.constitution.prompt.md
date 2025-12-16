---
id: 1
title: Update Constitution for AI Sub-Agents
stage: constitution
date: 2025-12-13
surface: agent
model: Claude Sonnet 4.5
feature: none
branch: master
user: Mubeen
command: /sp.constitution
labels: [constitution, setup, governance, ai-agents]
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

Please read the existing constitution for my Basic Command‑Line Todo Application and update it to support AI sub‑agents and skills.

Keep all current principles, but:

Add a new core principle that allows multiple AI sub‑agents and reusable skills, as long as they follow this constitution and the spec‑driven workflow.

State that each sub‑agent must have a clear, narrow role (for example: writing specs, planning, implementation, testing, or refactoring) and must not bypass the specification or plan.

In the Technical Standards section, add that sub‑agents and skills should read the constitution and specs first, then work only on focused tasks such as generating tests, improving error messages, or refactoring.

In the Governance section, add that every sub‑agent or skill must be documented in the repository (for example in CLAUDE.md or agents-and-skills.md) and they must not introduce features that conflict with the constitution (like persistence or a GUI) unless the constitution is officially updated.

## Response snapshot

# CLI Todo Application Constitution

## Core Principles

### I. Command-Line First
The application must be primarily accessible via command-line interface with clear, intuitive commands. All functionality should be available through CLI commands following standard conventions (e.g., `todo add`, `todo list`, `todo complete`). This ensures simplicity, accessibility, and compatibility with shell environments and automation.

### II. In-Memory State Management
All task data must be stored in memory only during the application's runtime. No persistent storage (files, databases) should be used beyond the process lifetime. This keeps the implementation simple and focused on core functionality without the complexity of data persistence.

### III. Test-First Development (NON-NEGOTIABLE)
All features must be developed with tests written first. Tests for core functionality (add, delete, update, list, complete) must be written before implementation. The Red-Green-Refactor cycle must be strictly followed to ensure reliable and maintainable code.

### IV. Type Safety and Documentation
All public functions must include type hints and clear docstrings. This ensures code clarity, enables better IDE support, and reduces errors. Type checking should be enforced as part of the development process.

### V. Clean Architecture and Modularity
The codebase must maintain clear separation between CLI interface and core task management logic. The application should be modular with well-defined interfaces, making it easy to understand, test, and maintain. Core logic should be independent of CLI concerns.

### VI. Python 3.13+ Standards
The application must leverage modern Python 3.13+ features and follow PEP 8 style guidelines. Code formatting should be consistent and enforced, with clear error messages for invalid user input.

### VII. AI Sub-Agent and Skills Integration
Multiple AI sub-agents and reusable skills are permitted as long as they follow this constitution and the spec-driven workflow. Each sub-agent must have a clear, narrow role (for example: writing specs, planning, implementation, testing, or refactoring) and must not bypass the specification or plan. This ensures that AI assistance remains structured and aligned with project principles.

## Technology and Architecture Constraints

The application must be built using Python 3.13+ with UV as the package and environment manager. Git must be used for version control. The project structure should follow a clear pattern with source code under `/src`, separating the CLI entry point from core logic modules.

Task representation must use a well-defined data structure (dataclass or class) containing at least: id, title, description, and is_completed status. The working console app must demonstrate: adding tasks, listing tasks with status indicators, updating task details, deleting tasks by ID, and marking tasks complete/incomplete.

Sub-agents and skills should read the constitution and specs first, then work only on focused tasks such as generating tests, improving error messages, or refactoring. This ensures that AI assistance remains targeted and aligned with project goals.

## Development Workflow

All new work must start from Spec-Kit Plus commands (`/sp.specify`, `/sp.plan`, `/sp.tasks`, `/sp.implement`, `/sp.clarify`) and must align with this constitution. Specifications must clearly describe user stories for all core features. Implementation must follow the generated spec and plan; changes to requirements should trigger an explicit spec/plan update, not ad-hoc coding.

Testing must include automated tests for core task management logic with a simple command to run them (e.g., `uv run pytest`). All tests must pass before merging changes. The focus should be on simplicity and readability over cleverness.

## Repository and Documentation Expectations

The repository must contain: constitution file, specs history folder, /src directory, README.md with UV setup + run instructions, and CLAUDE.md with Claude Code usage. The README must describe how to install dependencies with UV, run the CLI, and run tests.

## Governance

This constitution supersedes all other development practices for this project. All pull requests and code reviews must verify compliance with these principles. Any amendments to this constitution require explicit documentation and approval. Code complexity must be justified with clear benefits. The constitution serves as the definitive guide for all development decisions.

Every sub-agent or skill must be documented in the repository (for example in CLAUDE.md or agents-and-skills.md) and they must not introduce features that conflict with the constitution (like persistence or a GUI) unless the constitution is officially updated. This ensures transparency and maintains the project's core focus.

**Version**: 1.2.0 | **Ratified**: 2025-12-13 | **Last Amended**: 2025-12-13

## Outcome

- ✅ Impact: Updated project constitution to version 1.2.0 with AI sub-agent and skills integration principle
- 🧪 Tests: none
- 📁 Files: Updated .specify/memory/constitution.md with enhanced constitution
- 🔁 Next prompts: Feature specification and planning with AI sub-agents
- 🧠 Reflection: Constitution now supports AI sub-agents while maintaining project focus and structure

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A