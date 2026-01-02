---

description: "Task list for implementing interactive REPL mode in Todo App"
---

# Tasks: Todo App Interactive REPL Mode

**Input**: Design documents from `/specs/[001-todo-app]/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project structure per implementation plan
- [ ] T002 Verify existing project structure with src/, __init__.py, main.py, todo.py, cli.py
- [ ] T003 [P] Verify Python 3.13+ environment and standard library dependencies

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [ ] T004 Complete Task dataclass implementation in src/todo.py with id, title, description, completed fields
- [ ] T005 Complete TodoList class implementation in src/todo.py with all required methods
- [ ] T006 [P] Implement all TodoList operations: add_task, get_all_tasks, get_task_by_id, update_task, delete_task, mark_complete, mark_incomplete
- [ ] T007 [P] Add proper error handling for invalid task IDs in src/todo.py
- [ ] T008 Verify argparse CLI subcommands are working in src/main.py and src/cli.py
- [ ] T009 Complete CLIHandler class implementation in src/cli.py with all subcommands

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 6 - Interactive REPL Mode (Priority: P3) 🎯

**Goal**: Implement a clean interactive REPL mode as the default entry point when no command-line arguments are provided

**Independent Test**: When the app is run with no arguments (python -m src.main), it should start an interactive command loop instead of showing argparse help or doing nothing.

### Implementation for User Story 6

- [ ] T010 [US6] Update main.py to detect when no CLI arguments are provided and start interactive mode
- [ ] T011 [US6] Implement run_interactive(todo_list: TodoList) function in main.py
- [ ] T012 [US6] Add welcome message: "Welcome to the Todo Python Console App!" in interactive mode
- [ ] T013 [US6] Add instructions: "Type 'help' for available commands or 'exit' to quit." in interactive mode
- [ ] T014 [US6] Implement main loop that prompts with "> " and reads user input using input()
- [ ] T015 [US6] Add input processing: strip and lowercase the input for command parsing
- [ ] T016 [US6] Implement 'add <title> [description]' command to add new tasks
- [ ] T017 [US6] Implement 'delete <id>' command to delete tasks by ID
- [ ] T018 [US6] Implement 'update <id> [title] [desc]' command to update tasks
- [ ] T019 [US6] Implement 'list' command to show all tasks with formatted table (ID, [ ]/[x], Title, Description)
- [ ] T020 [US6] Implement 'complete <id>' command to toggle task completion
- [ ] T021 [US6] Implement 'help' command to show available commands with descriptions
- [ ] T022 [US6] Implement 'exit' command to print "Goodbye!" and exit the loop
- [ ] T023 [US6] After every operation (except help/exit), automatically call list() to show updated tasks
- [ ] T024 [US6] Handle errors gracefully (invalid ID, missing args) with clear messages
- [ ] T025 [US6] Ensure existing argparse subcommand behavior still works as fallback when arguments are provided

**Checkpoint**: At this point, User Story 6 should be fully functional and testable independently

---

## Phase 4: User Story 1 - Add New Task (Priority: P1) 🎯 MVP

**Goal**: Allow users to add a new task to their todo list with a title and description via both CLI and interactive modes

**Independent Test**: Can be fully tested by adding a task via command line or interactive mode and verifying it appears in the list.

### Implementation for User Story 1

- [ ] T026 [US1] Implement CLI command for adding tasks: `todo add --title <title> --description <description>`
- [ ] T027 [US1] Ensure interactive 'add <title> [description]' command works correctly
- [ ] T028 [US1] Validate that title is not empty when adding tasks
- [ ] T029 [US1] Verify new tasks are assigned auto-incrementing IDs
- [ ] T030 [US1] Verify new tasks are marked as incomplete by default

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 5: User Story 2 - View All Tasks (Priority: P1)

**Goal**: Allow users to see all their tasks with their completion status, title, and description in a formatted output

**Independent Test**: Can be fully tested by adding tasks and then listing them to verify they appear correctly with proper formatting.

### Implementation for User Story 2

- [ ] T031 [US2] Implement CLI command for listing tasks: `todo list`
- [ ] T032 [US2] Ensure interactive 'list' command works correctly with formatted table
- [ ] T033 [US2] Format output with columns: ID, Status ([ ]/[x]), Title, Description
- [ ] T034 [US2] Handle case when there are no tasks to display
- [ ] T035 [US2] Ensure consistent formatting across both CLI and interactive modes

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 6: User Story 5 - Mark Task Complete/Incomplete (Priority: P2)

**Goal**: Allow users to mark a task as complete or incomplete by providing its ID

**Independent Test**: Can be fully tested by marking a task as complete/incomplete and verifying the status changes when viewing the task list.

### Implementation for User Story 5

- [ ] T036 [US5] Implement CLI command for marking complete: `todo complete <id>`
- [ ] T037 [US5] Implement CLI command for marking incomplete: `todo incomplete <id>`
- [ ] T038 [US5] Ensure interactive 'complete <id>' command works correctly
- [ ] T039 [US5] Validate that the task ID exists before attempting to mark complete/incomplete
- [ ] T040 [US5] Verify the completion status changes correctly in the task list

**Checkpoint**: At this point, User Stories 1, 2, and 5 should all work independently

---

## Phase 7: User Story 3 - Update Task (Priority: P2)

**Goal**: Allow users to modify the title or description of an existing task by providing its ID

**Independent Test**: Can be fully tested by updating a task's title or description and verifying the changes are reflected when viewing the task list.

### Implementation for User Story 3

- [ ] T041 [US3] Implement CLI command for updating tasks: `todo update <id> --title <title> --description <description>`
- [ ] T042 [US3] Ensure interactive 'update <id> [title] [desc]' command works correctly
- [ ] T043 [US3] Allow updating only title or only description while preserving other fields
- [ ] T044 [US3] Validate that the task ID exists before attempting to update
- [ ] T045 [US3] Validate that title is not empty when updating

**Checkpoint**: At this point, User Stories 1, 2, 3, and 5 should all work independently

---

## Phase 8: User Story 4 - Delete Task (Priority: P2)

**Goal**: Allow users to remove a task from their list by providing its ID

**Independent Test**: Can be fully tested by deleting a task and verifying it no longer appears in the task list.

### Implementation for User Story 4

- [ ] T046 [US4] Implement CLI command for deleting tasks: `todo delete <id>`
- [ ] T047 [US4] Ensure interactive 'delete <id>' command works correctly
- [ ] T048 [US4] Validate that the task ID exists before attempting to delete
- [ ] T049 [US4] Verify the task is completely removed from the list
- [ ] T050 [US4] Handle error case when trying to delete a non-existent task

**Checkpoint**: At this point, all user stories should now be independently functional

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T051 [P] Update README.md with setup and usage instructions for both CLI and interactive modes
- [ ] T052 [P] Update QWEN.md with project-specific context for the AI assistant
- [ ] T053 Code cleanup and refactoring across all modules
- [ ] T054 [P] Add type hints to all functions and methods if not already present
- [ ] T055 [P] Add docstrings to all functions and classes following Google-style format
- [ ] T056 Run quickstart.md validation to ensure all functionality works as described
- [ ] T057 Test error handling for edge cases (invalid IDs, empty titles, etc.)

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

- **User Story 6 (P3)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May depend on US1 for task creation but should be independently testable
- **User Story 5 (P2)**: Can start after Foundational (Phase 2) - May depend on US1 for task existence but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May depend on US1 for task existence but should be independently testable
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - May depend on US1 for task existence but should be independently testable

### Within Each User Story

- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 6

```bash
# Launch all implementation tasks for User Story 6 together:
Task: "Update main.py to detect when no CLI arguments are provided and start interactive mode"
Task: "Implement run_interactive(todo_list: TodoList) function in main.py"
Task: "Add welcome message: 'Welcome to the Todo Python Console App!' in interactive mode"
Task: "Add instructions: 'Type 'help' for available commands or 'exit' to quit.' in interactive mode"
Task: "Implement main loop that prompts with '> ' and reads user input using input()"
```

---

## Implementation Strategy

### MVP First (User Story 6 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 6 (Interactive REPL Mode)
4. **STOP and VALIDATE**: Test User Story 6 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 6 → Test independently → Deploy/Demo (Interactive mode!)
3. Add User Story 1 → Test independently → Deploy/Demo
4. Add User Story 2 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 6 (Interactive REPL)
   - Developer B: User Story 1 (Add Task)
   - Developer C: User Story 2 (View Tasks)
   - Developer D: User Story 5 (Complete/Incomplete)
   - Developer E: User Story 3 (Update Task)
   - Developer F: User Story 4 (Delete Task)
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