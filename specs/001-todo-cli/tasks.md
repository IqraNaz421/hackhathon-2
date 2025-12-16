---
description: "Task list for CLI Todo Application implementation"
---

# Tasks: CLI Todo Application

**Input**: Design documents from `/specs/001-todo-cli/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Test-driven development approach requested per constitution principle III.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure with src/ and tests/ directories
- [x] T002 Initialize Python project with pyproject.toml and basic dependencies
- [x] T003 [P] Configure linting and formatting tools (ruff, black, mypy)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create Task data model in src/todo_app/models.py based on data-model.md
- [x] T005 Create TaskService for core logic in src/todo_app/services.py
- [x] T006 [P] Create CLI argument parser structure in src/todo_app/cli.py
- [x] T007 Create main application entry point in src/todo_app/__main__.py
- [x] T008 Configure error handling and logging infrastructure in src/todo_app/exceptions.py
- [x] T009 Setup in-memory TaskList management in src/todo_app/services.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new tasks to the todo list with a description via command line

**Independent Test**: Can run `todo add "Buy groceries"` and verify the task appears in the list with unique ID and incomplete status

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T010 [P] [US1] Unit test for Task model creation in tests/test_models.py
- [x] T011 [P] [US1] Unit test for TaskService.add_task method in tests/test_services.py
- [x] T012 [P] [US1] Integration test for adding task via CLI in tests/test_cli.py

### Implementation for User Story 1

- [x] T013 [US1] Implement Task data model with id, title, is_completed in src/todo_app/models.py
- [x] T014 [US1] Implement TaskService.add_task method in src/todo_app/services.py
- [x] T015 [US1] Implement CLI add command in src/todo_app/cli.py
- [x] T016 [US1] Add validation for task title not being empty in src/todo_app/models.py
- [x] T017 [US1] Add auto-incrementing ID functionality in TaskService in src/todo_app/services.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - List All Tasks (Priority: P1)

**Goal**: Enable users to view all their tasks with their current status and ID

**Independent Test**: Can run `todo list` and verify all tasks are displayed with their ID, status (complete/incomplete), and description

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [x] T018 [P] [US2] Unit test for TaskService.list_tasks method in tests/test_services.py
- [x] T019 [P] [US2] Integration test for listing tasks via CLI in tests/test_cli.py

### Implementation for User Story 2

- [x] T020 [US2] Implement TaskService.list_tasks method in src/todo_app/services.py
- [x] T021 [US2] Implement CLI list command in src/todo_app/cli.py
- [x] T022 [US2] Add formatted output for task listing in src/todo_app/cli.py
- [x] T023 [US2] Handle empty task list case with appropriate message in src/todo_app/cli.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Tasks Complete/Incomplete (Priority: P2)

**Goal**: Enable users to update the status of a task by marking it as complete or incomplete using the task ID

**Independent Test**: Can run `todo complete 1` and verify task with ID 1 has status "complete", then run `todo incomplete 1` and verify status changes back to "incomplete"

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [x] T024 [P] [US3] Unit test for TaskService.mark_complete method in tests/test_services.py
- [x] T025 [P] [US3] Unit test for TaskService.mark_incomplete method in tests/test_services.py
- [x] T026 [P] [US3] Integration test for marking tasks via CLI in tests/test_cli.py

### Implementation for User Story 3

- [x] T027 [US3] Implement TaskService.mark_complete method in src/todo_app/services.py
- [x] T028 [US3] Implement TaskService.mark_incomplete method in src/todo_app/services.py
- [x] T029 [US3] Implement CLI complete command in src/todo_app/cli.py
- [x] T030 [US3] Implement CLI incomplete command in src/todo_app/cli.py
- [x] T031 [US3] Add error handling for non-existent task IDs in src/todo_app/services.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Update Task Description (Priority: P3)

**Goal**: Enable users to modify the description of an existing task by providing the task ID and new description

**Independent Test**: Can run `todo update 1 "New description"` and verify the task with ID 1 has the updated description

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [x] T032 [P] [US4] Unit test for TaskService.update_task method in tests/test_services.py
- [x] T033 [P] [US4] Integration test for updating task via CLI in tests/test_cli.py

### Implementation for User Story 4

- [x] T034 [US4] Implement TaskService.update_task method in src/todo_app/services.py
- [x] T035 [US4] Implement CLI update command in src/todo_app/cli.py
- [x] T036 [US4] Add validation for updated task title not being empty in src/todo_app/services.py
- [x] T037 [US4] Add error handling for non-existent task IDs in update operation in src/todo_app/services.py

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---

## Phase 7: User Story 5 - Delete Task by ID (Priority: P3)

**Goal**: Enable users to remove a task from their list by specifying the task ID

**Independent Test**: Can run `todo delete 1` and verify the task with ID 1 is removed from the list, and running `todo delete 99` shows appropriate error message

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [x] T038 [P] [US5] Unit test for TaskService.delete_task method in tests/test_services.py
- [x] T039 [P] [US5] Integration test for deleting task via CLI in tests/test_cli.py

### Implementation for User Story 5

- [x] T040 [US5] Implement TaskService.delete_task method in src/todo_app/services.py
- [x] T041 [US5] Implement CLI delete command in src/todo_app/cli.py
- [x] T042 [US5] Add error handling for non-existent task IDs in delete operation in src/todo_app/services.py
- [x] T043 [US5] Update ID management to handle gaps after deletion in src/todo_app/services.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T044 [P] Add comprehensive documentation in README.md
- [x] T045 [P] Add type hints to all functions and methods across all modules
- [x] T046 Code cleanup and refactoring of all modules
- [x] T047 [P] Additional unit tests in tests/unit/
- [x] T048 Add help command implementation in src/todo_app/cli.py
- [x] T049 Run quickstart.md validation to ensure all commands work as expected

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3/US4 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints/cli
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for Task model creation in tests/test_models.py"
Task: "Unit test for TaskService.add_task method in tests/test_services.py"
Task: "Integration test for adding task via CLI in tests/test_cli.py"

# Launch all implementation for User Story 1 together:
Task: "Implement Task data model with id, title, is_completed in src/todo_app/models.py"
Task: "Implement TaskService.add_task method in src/todo_app/services.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence