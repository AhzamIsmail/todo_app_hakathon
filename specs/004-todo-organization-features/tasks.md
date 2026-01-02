# Tasks: Todo Organization & Usability Features

**Feature**: Todo Organization & Usability Features
**Branch**: `004-todo-organization-features`
**Spec**: [spec.md](spec.md)
**Plan**: [plan.md](plan.md)
**Created**: Tuesday, December 30, 2025

## Implementation Strategy

Implement the Intermediate Level features (Organization & Usability) for the existing Basic Todo console app. The approach follows the 8-phase plan from the implementation plan, with each user story implemented as a complete, independently testable increment. The implementation extends the existing Task and TodoList classes without breaking existing functionality.

## Dependencies

- Python 3.13+
- All code in `/src` directory
- Existing Basic Level functionality (add, list, update, delete, complete, interactive REPL, help, exit) remains unchanged

## Parallel Execution Examples

- Tasks T005-T008 can be executed in parallel as they modify different files
- User Story 1 and User Story 2 can be developed in parallel after foundational tasks are complete

## Phase 1: Setup

- [X] T001 Create git branch `004-todo-organization-features`
- [X] T002 Verify existing project structure with src/, __init__.py, main.py, todo.py, cli.py
- [X] T003 [P] Verify Python 3.13+ environment and standard library dependencies
- [X] T004 [P] Confirm existing functionality works before making changes (add, list, update, delete, complete, help, exit)

## Phase 2: Foundational Tasks

- [X] T005 Update Task dataclass in `src/todo.py` to include priority field with Priority enum
- [X] T006 Update Task dataclass in `src/todo.py` to include tags field as list of strings
- [X] T007 [P] Add Priority enum definition in `src/todo.py` with HIGH, MEDIUM, LOW values
- [X] T008 [P] Update TodoList class initialization to handle new Task fields properly

## Phase 3: User Story 1 - Add Priority Levels to Tasks (Priority: P1)

**Goal**: As a user of the Todo console app, I want to be able to assign priority levels (high, medium, low) to my tasks so that I can better organize and focus on the most important tasks first.

**Independent Test**: Can be fully tested by adding tasks with different priority levels and verifying they are correctly stored and displayed with priority indicators. This delivers immediate value by allowing users to distinguish important tasks.

**Acceptance Scenarios**:
1. When user assigns a priority level (high/medium/low), the task displays with the appropriate priority indicator (H/M/L)
2. When no priority is specified for a new task, the task defaults to medium priority
3. When user updates the priority, the task reflects the new priority level

- [X] T009 [US1] Implement `set_task_priority(task_id, priority)` method in TodoList class
- [X] T010 [US1] Add validation to ensure priority is one of the enum values
- [X] T011 [US1] Update task display format in `list_tasks()` to show priority indicators [H/M/L]
- [X] T012 [US1] Add 'priority' command to interactive REPL: `priority <id> <high|medium|low>`
- [X] T013 [US1] Test priority assignment functionality with various inputs

## Phase 4: User Story 2 - Add Tags/Categories to Tasks (Priority: P1)

**Goal**: As a user of the Todo console app, I want to be able to add tags (work, home, personal, urgent) to my tasks so that I can categorize and group them by context or topic.

**Independent Test**: Can be fully tested by adding tasks with different tags and verifying they are correctly stored and displayed. This delivers value by allowing users to categorize their tasks.

**Acceptance Scenarios**:
1. When user assigns one or more tags to a task, the task displays with the assigned tags
2. When user updates the tags, the task reflects the new tags
3. When user removes a tag, the task no longer displays that tag

- [X] T014 [US2] Implement `add_task_tag(task_id, tag)` method in TodoList class
- [X] T015 [US2] Implement `remove_task_tag(task_id, tag)` method in TodoList class
- [X] T016 [US2] Update task display format in `list_tasks()` to show tags [tag1 tag2]
- [X] T017 [US2] Add 'tag' command to interactive REPL: `tag <id> add <tag1> [tag2...]`
- [X] T018 [US2] Add 'tag remove' command to interactive REPL: `tag <id> remove <tag>`
- [X] T019 [US2] Test tag functionality with various inputs and edge cases

## Phase 5: User Story 3 - Search Tasks by Keyword (Priority: P2)

**Goal**: As a user of the Todo console app, I want to be able to search tasks by keyword in the title or description so that I can quickly find specific tasks among many.

**Independent Test**: Can be fully tested by creating multiple tasks with different titles/descriptions and searching for specific keywords. This delivers value by making it easier to locate specific tasks.

**Acceptance Scenarios**:
1. When user searches for a keyword that appears in a task title/description, only matching tasks are displayed
2. When user searches for a keyword that doesn't exist, no tasks are displayed or a "no results" message appears

- [X] T020 [US3] Implement `search_tasks(keyword)` method in TodoList class
- [X] T021 [US3] Add 'search' command to interactive REPL: `search <keyword>`
- [X] T022 [US3] Implement case-insensitive substring matching in title and description
- [X] T023 [US3] Test search functionality with various inputs and edge cases

## Phase 6: User Story 4 - Filter Tasks by Various Criteria (Priority: P2)

**Goal**: As a user of the Todo console app, I want to be able to filter tasks by status (active/completed), priority (high/medium/low), or tag so that I can focus on specific subsets of tasks.

**Independent Test**: Can be fully tested by filtering tasks by different criteria and verifying the correct subset is displayed. This delivers value by allowing users to focus on relevant tasks.

**Acceptance Scenarios**:
1. When user filters by status (active/completed), only tasks with the specified status are displayed
2. When user filters by priority (high/medium/low), only tasks with the specified priority are displayed
3. When user filters by tag, only tasks with the specified tag are displayed

- [X] T024 [US4] Implement `filter_tasks(filter_type, filter_value)` method in TodoList class
- [X] T025 [US4] Add 'filter status' command to interactive REPL: `filter status <active|completed>`
- [X] T026 [US4] Add 'filter priority' command to interactive REPL: `filter priority <high|medium|low>`
- [X] T027 [US4] Add 'filter tag' command to interactive REPL: `filter tag <tag>`
- [X] T028 [US4] Test filter functionality with various inputs and edge cases

## Phase 7: User Story 5 - Sort Tasks by Different Criteria (Priority: P3)

**Goal**: As a user of the Todo console app, I want to be able to sort tasks by priority, alphabetically (title), or manually so that I can organize them in a way that makes sense for my workflow.

**Independent Test**: Can be fully tested by sorting tasks by different criteria and verifying they are displayed in the correct order. This delivers value by allowing users to organize tasks according to their needs.

**Acceptance Scenarios**:
1. When user sorts by priority, tasks are displayed in priority order (high to low)
2. When user sorts alphabetically, tasks are displayed in alphabetical order by title
3. When user sorts by other criteria, tasks are displayed in the appropriate order

- [X] T029 [US5] Implement `sort_tasks(sort_type)` method in TodoList class
- [X] T030 [US5] Add 'sort priority' command to interactive REPL: `sort priority`
- [X] T031 [US5] Add 'sort alpha' command to interactive REPL: `sort alpha`
- [X] T032 [US5] Test sort functionality with various inputs and edge cases

## Phase 8: User Story 6 - Update Interactive Commands and Help Menu (Priority: P3)

**Goal**: As a user of the Todo console app, I want to have new interactive commands for all the new features and an updated help menu so that I can easily discover and use the new functionality.

**Independent Test**: Can be fully tested by using the new commands and checking the help menu. This delivers value by making the new features accessible to users.

**Acceptance Scenarios**:
1. When user types a new command (e.g., priority, tag, search, filter, sort), the command executes correctly
2. When user types help, the help menu shows all new commands clearly

- [X] T033 [US6] Update `print_help()` function to include all new commands
- [X] T034 [US6] Enhance 'list' command to support optional flags: `list --search <keyword>`, `list --filter <type> <value>`, `list --sort <type>`
- [X] T035 [US6] Add comprehensive error handling for new commands
- [X] T036 [US6] Test all new commands with various inputs and edge cases
- [X] T037 [US6] Verify existing functionality remains unchanged

## Phase 9: Polish & Cross-Cutting Concerns

- [X] T038 Add comprehensive docstrings to all new methods and functions
- [X] T039 Ensure all new code follows PEP8 standards
- [X] T040 Add type hints to all new functions and methods
- [X] T041 Test integration of all features together
- [X] T042 Verify performance goals are met (<2 seconds for search/filter/sort operations)
- [X] T043 Update README with examples of new organization features
- [X] T044 Create demo script showing all new features for judges
- [X] T045 Final integration testing to ensure no regression of existing functionality