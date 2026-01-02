---

description: "Task list for implementing interactive REPL mode in Todo App"
---

# Tasks: Todo App Interactive REPL Mode

**Input**: Design documents from `/specs/[002-todo-interactive-repl]/`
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

## Phase 3: User Story 1 - Interactive REPL Mode (Priority: P1) 🎯 MVP

**Goal**: Implement a polished interactive REPL mode as the primary interface for the Todo application. When run with no arguments, the application will start an interactive command loop with a welcome message, instructions, and a prompt.

**Independent Test**: Can be fully tested by running the app with no arguments and verifying it enters interactive mode with the correct welcome message, instructions, and prompt.

### Implementation for User Story 1

- [ ] T010 [US1] Update main.py to detect when no CLI arguments are provided (len(sys.argv) == 1) and start interactive mode
- [ ] T011 [US1] Implement run_interactive(todo_list: TodoList) function in main.py
- [ ] T012 [US1] Add welcome message: "Welcome to the Todo Python Console App!" in interactive mode
- [ ] T013 [US1] Add instructions: "Type 'help' for available commands or 'exit' to quit." in interactive mode
- [ ] T014 [US1] Implement main loop that prompts with "> " and reads user input using input()
- [ ] T015 [US1] Add input processing: strip and lowercase the input for command parsing
- [ ] T016 [US1] Implement simple command parsing using .split() method
- [ ] T017 [US1] Implement 'help' command to show available commands with descriptions
- [ ] T018 [US1] Implement 'exit' command to print "Goodbye!" and exit the loop
- [ ] T019 [US1] Implement error handling for unknown commands with "Unknown command. Type 'help' for available commands." message
- [ ] T020 [US1] Ensure existing argparse subcommand behavior still works as fallback when arguments are provided

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Add Tasks via Interactive Mode (Priority: P1)

**Goal**: Allow users to add new tasks to their todo list using the interactive REPL interface with a simple command format that supports optional descriptions.

**Independent Test**: Can be fully tested by entering the 'add' command in interactive mode and verifying the task appears in the list.

### Implementation for User Story 2

- [ ] T021 [US2] Implement 'add <title> [description]' command in the interactive mode
- [ ] T022 [US2] Parse add command: first argument after 'add' is title, everything else is description (allowing spaces)
- [ ] T023 [US2] Call TodoList.add_task method with parsed title and description
- [ ] T024 [US2] Validate that title is not empty when adding tasks
- [ ] T025 [US2] Show helpful error message for missing arguments: "Usage: add <title> [description]"
- [ ] T026 [US2] After adding task, automatically show updated task list

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - View Tasks with Formatted Output (Priority: P1)

**Goal**: Allow users to see all their tasks in a clean, formatted table that shows ID, completion status, title, and description.

**Independent Test**: Can be fully tested by adding tasks and then using the 'list' command to verify they appear correctly formatted.

### Implementation for User Story 3

- [ ] T027 [US3] Implement 'list' command to show all tasks with formatted table
- [ ] T028 [US3] Format output with columns: ID, Status ([ ]/[x]), Title, Description
- [ ] T029 [US3] Implement fixed-width column formatting to maintain alignment
- [ ] T030 [US3] Handle case when there are no tasks: show "No tasks yet. Add one with 'add'!"
- [ ] T031 [US3] Ensure consistent formatting across both CLI and interactive modes
- [ ] T032 [US3] After other commands (except help/exit), automatically show updated task list

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently

---

## Phase 6: User Story 4 - Update and Manage Tasks (Priority: P2)

**Goal**: Allow users to update, delete, and mark tasks as complete/incomplete using simple commands in the interactive mode.

**Independent Test**: Can be fully tested by performing update, delete, and completion operations and verifying the changes are reflected in the task list.

### Implementation for User Story 4

- [ ] T033 [US4] Implement 'update <id> [title] [desc]' command to update tasks
- [ ] T034 [US4] Parse update command: after ID, optional title and description
- [ ] T035 [US4] Call TodoList.update_task method with parsed parameters
- [ ] T036 [US4] Implement 'delete <id>' command to delete tasks by ID
- [ ] T037 [US4] Call TodoList.delete_task method with parsed ID
- [ ] T038 [US4] Implement 'complete <id>' command to toggle task completion
- [ ] T039 [US4] Call TodoList.mark_complete method with parsed ID
- [ ] T040 [US4] Implement 'incomplete <id>' command to mark task as incomplete
- [ ] T041 [US4] Call TodoList.mark_incomplete method with parsed ID
- [ ] T042 [US4] Validate that the task ID exists before attempting operations
- [ ] T043 [US4] Show error message "Task with ID X not found." for invalid IDs
- [ ] T044 [US4] After update/delete/complete/incomplete operations, automatically show updated task list

**Checkpoint**: At this point, User Stories 1, 2, 3, and 4 should all work independently

---

## Phase 7: User Story 5 - Help and Exit Commands (Priority: P2)

**Goal**: Allow users to access help information about available commands and be able to exit the application cleanly.

**Independent Test**: Can be fully tested by entering 'help' and 'exit' commands and verifying the correct behavior.

### Implementation for User Story 5

- [ ] T045 [US5] Implement exact help menu as specified: "Available commands: add <title> [description] - Add a new task delete <id> - Delete a task by ID update <id> [title] [desc] - Update a task's title and/or description list - List all tasks complete <id> - Mark a task as complete/incomplete help - Show this help message exit - Exit the application"
- [ ] T046 [US5] Ensure 'exit' command prints "Goodbye!" and terminates cleanly
- [ ] T047 [US5] Verify all help text matches the specification exactly

**Checkpoint**: At this point, all user stories should now be independently functional

---

## Phase 8: User Story 6 - Fallback CLI Subcommands (Priority: P3)

**Goal**: Maintain backward compatibility with existing argparse subcommands when arguments are provided.

**Independent Test**: Can be fully tested by running the application with CLI arguments and verifying the argparse subcommands work as expected.

### Implementation for User Story 6

- [ ] T048 [US6] Verify CLI subcommand 'add' works with --title and --description arguments
- [ ] T049 [US6] Verify CLI subcommand 'list' works correctly
- [ ] T050 [US6] Verify CLI subcommand 'update' works with ID and optional title/description arguments
- [ ] T051 [US6] Verify CLI subcommand 'delete' works with ID argument
- [ ] T052 [US6] Verify CLI subcommand 'complete' works with ID argument
- [ ] T053 [US6] Verify CLI subcommand 'incomplete' works with ID argument
- [ ] T054 [US6] Ensure all CLI subcommands maintain their original functionality

---

## Phase 9: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T055 [P] Update README.md with setup and usage instructions for both CLI and interactive modes
- [ ] T056 [P] Update QWEN.md with project-specific context for the AI assistant
- [ ] T057 Code cleanup and refactoring across all modules
- [ ] T058 [P] Add type hints to all functions and methods if not already present
- [ ] T059 [P] Add docstrings to all functions and classes following Google-style format
- [ ] T060 Run quickstart.md validation to ensure all functionality works as described
- [ ] T061 Test error handling for edge cases (invalid IDs, empty titles, etc.)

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
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May depend on US1 for interactive mode but should be independently testable
- **User Story 3 (P1)**: Can start after Foundational (Phase 2) - May depend on US1 for interactive mode but should be independently testable
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - May depend on US1 for interactive mode but should be independently testable
- **User Story 5 (P2)**: Can start after Foundational (Phase 2) - May depend on US1 for interactive mode but should be independently testable
- **User Story 6 (P3)**: Can start after Foundational (Phase 2) - May depend on US1 for basic functionality but should be independently testable

### Within Each User Story

- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all implementation tasks for User Story 1 together:
Task: "Update main.py to detect when no CLI arguments are provided (len(sys.argv) == 1) and start interactive mode"
Task: "Implement run_interactive(todo_list: TodoList) function in main.py"
Task: "Add welcome message: 'Welcome to the Todo Python Console App!' in interactive mode"
Task: "Add instructions: 'Type 'help' for available commands or 'exit' to quit.' in interactive mode"
Task: "Implement main loop that prompts with '> ' and reads user input using input()"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Interactive REPL Mode)
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (Interactive mode!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1 (Interactive REPL)
   - Developer B: User Story 2 (Add Task)
   - Developer C: User Story 3 (View Tasks)
   - Developer D: User Story 4 (Update/Delete/Complete)
   - Developer E: User Story 5 (Help/Exit)
   - Developer F: User Story 6 (CLI Fallback)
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