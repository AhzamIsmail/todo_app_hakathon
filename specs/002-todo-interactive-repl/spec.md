# Feature Specification: Todo App Interactive REPL Interface

**Feature Branch**: `002-todo-interactive-repl`
**Created**: 2025-06-13
**Status**: Draft
**Input**: User description: "Build a simple in-memory command-line Todo application in Python with polished interactive REPL interface Target audience: Hackathon judges evaluating spec-driven development, clean code, and user-friendly console experience using Spec-Kit Plus and Qwen Code Focus: Fully functional, demonstrable console Todo app where the primary interface is an interactive REPL loop (like a mini shell) – easy to demo live Success criteria: - When run with no arguments (uv run main.py), app immediately starts interactive mode with: - Welcome message: 'Welcome to the Todo Python Console App!' - Instruction: 'Type ''help'' for available commands or ''exit'' to quit.' - Prompt: '> ' - User can type simple commands directly: - add <title> [description] → adds task (description optional, can have spaces) - list → shows all tasks in clean formatted table with ID, [ ]/[x] status, title, description - update <id> [title] [desc] → updates title and/or description - delete <id> → deletes task - complete <id> → toggles completion - help → shows full help menu (exactly formatted as in screenshot) - exit → prints 'Goodbye!' and exits - After every command (except help/exit), automatically shows updated task list - Graceful error messages (e.g., 'Task with ID 5 not found', 'Unknown command...') - App can still support argparse subcommands as backup (e.g., uv run main.py add 'title' 'desc') - Code fully follows constitution.md (type hints, docstrings, PEP8, modular structure) - Zero external dependencies (standard library only) - Clean project structure with /src, proper modules, and readable code Constraints: - Python 3.13+ only - All source in /src folder - Main entry: src/main.py - Primary mode: Interactive REPL when no args given - Fallback: argparse subcommands when arguments provided - In-memory only – no saving - Use dataclass for Task, TodoList class for logic - Simple but professional output formatting (aligned columns, [ ] [x] indicators) - Keep implementation minimal and focused Not building: - File persistence or database - GUI or web interface - Advanced features (due dates, priorities, tags, sorting) - Unit tests (basic phase) - Colored output or external table libraries - Complex parsing (keep command parsing simple with string split) Deliverables: - GitHub repo with constitution.md, specs/history, /src code, README.md (with usage + demo steps), QWEN.md - Smooth, live-demo-ready console app jo judges ke saamne 2 minute mein saare features dikha sake"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Interactive REPL Mode (Priority: P1)

A user wants to run the Todo application and immediately enter an interactive command loop where they can manage their tasks using simple commands. When the user runs the application with no arguments, it should start an interactive session with a welcome message and prompt.

**Why this priority**: This is the primary interface for the application as specified in the requirements. It provides the main user experience that will be demonstrated to hackathon judges and is the core differentiator of this application.

**Independent Test**: Can be fully tested by running the app with no arguments and verifying it enters interactive mode with the correct welcome message, instructions, and prompt.

**Acceptance Scenarios**:

1. **Given** the application is installed and accessible, **When** user runs the application with no arguments (python -m src.main), **Then** the application starts interactive mode with welcome message "Welcome to the Todo Python Console App!" and instructions "Type 'help' for available commands or 'exit' to quit."
2. **Given** the application is in interactive mode, **When** user types a valid command like "add Buy groceries", **Then** the task is added and the updated task list is displayed automatically

---

### User Story 2 - Add Tasks via Interactive Mode (Priority: P1)

A user wants to add new tasks to their todo list using the interactive REPL interface with a simple command format that supports optional descriptions.

**Why this priority**: This is a core functionality of any todo application and essential for the user to be able to build their task list in the interactive mode.

**Independent Test**: Can be fully tested by entering the 'add' command in interactive mode and verifying the task appears in the list.

**Acceptance Scenarios**:

1. **Given** the application is in interactive mode, **When** user types "add Buy groceries", **Then** a new task with title "Buy groceries" is added to the list with an auto-generated ID and marked as incomplete
2. **Given** the application is in interactive mode, **When** user types "add Buy groceries from the market", **Then** a new task with title "Buy groceries" and description "from the market" is added to the list

---

### User Story 3 - View Tasks with Formatted Output (Priority: P1)

A user wants to see all their tasks in a clean, formatted table that shows ID, completion status, title, and description.

**Why this priority**: This is essential for users to see what they have to do and track their progress. The formatted output is specifically mentioned in the requirements.

**Independent Test**: Can be fully tested by adding tasks and then using the 'list' command to verify they appear correctly formatted.

**Acceptance Scenarios**:

1. **Given** the application has multiple tasks, **When** user types "list" in interactive mode, **Then** all tasks are displayed in a formatted table with columns for ID, Status ([ ]/[x]), Title, and Description
2. **Given** the application has no tasks, **When** user types "list" in interactive mode, **Then** a clear message indicates there are no tasks

---

### User Story 4 - Update and Manage Tasks (Priority: P2)

A user wants to update, delete, and mark tasks as complete/incomplete using simple commands in the interactive mode.

**Why this priority**: These are core CRUD operations that make the todo application functional beyond just adding tasks.

**Independent Test**: Can be fully tested by performing update, delete, and completion operations and verifying the changes are reflected in the task list.

**Acceptance Scenarios**:

1. **Given** a task exists with ID 1, **When** user types "update 1 New title", **Then** the task's title is updated and the updated list is shown
2. **Given** a task exists with ID 1, **When** user types "complete 1", **Then** the task is marked as complete ([x]) and the updated list is shown
3. **Given** a task exists with ID 1, **When** user types "delete 1", **Then** the task is removed from the list and the updated list is shown

---

### User Story 5 - Help and Exit Commands (Priority: P2)

A user wants to access help information about available commands and be able to exit the application cleanly.

**Why this priority**: These are essential for usability and proper application termination.

**Independent Test**: Can be fully tested by entering 'help' and 'exit' commands and verifying the correct behavior.

**Acceptance Scenarios**:

1. **Given** the application is in interactive mode, **When** user types "help", **Then** a full help menu is displayed showing all available commands with descriptions
2. **Given** the application is in interactive mode, **When** user types "exit", **Then** the application prints "Goodbye!" and terminates cleanly

---

### User Story 6 - Fallback CLI Subcommands (Priority: P3)

A user wants to use traditional CLI subcommands when arguments are provided, maintaining compatibility with the existing interface.

**Why this priority**: This maintains backward compatibility and provides an alternative interface for users who prefer traditional CLI commands.

**Independent Test**: Can be fully tested by running the application with CLI arguments and verifying the argparse subcommands work as expected.

**Acceptance Scenarios**:

1. **Given** the application is run with arguments like "python -m src.main add 'Buy groceries'", **When** the command is executed, **Then** the task is added and the application exits normally
2. **Given** the application is run with arguments like "python -m src.main list", **When** the command is executed, **Then** the task list is displayed and the application exits normally

### Edge Cases

- What happens when a user tries to update/delete/complete a task with an ID that doesn't exist? (Should show a clear error message)
- How does the system handle empty titles or descriptions? (Should validate and show appropriate error messages)
- What happens when a user enters unknown commands in interactive mode? (Should show "Unknown command" message)
- How does the system handle very long titles or descriptions? (Should display appropriately without breaking formatting)
- What happens when the application is closed? (All data is lost since it's in-memory only)

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST start interactive REPL mode when run with no arguments
- **FR-002**: System MUST display welcome message "Welcome to the Todo Python Console App!" when entering interactive mode
- **FR-003**: System MUST display instructions "Type 'help' for available commands or 'exit' to quit." when entering interactive mode
- **FR-004**: System MUST prompt with "> " in the interactive mode
- **FR-005**: System MUST support "add <title> [description]" command to add tasks in interactive mode
- **FR-006**: System MUST support "list" command to show all tasks in formatted table in interactive mode
- **FR-007**: System MUST support "update <id> [title] [desc]" command to update tasks in interactive mode
- **FR-008**: System MUST support "delete <id>" command to delete tasks in interactive mode
- **FR-009**: System MUST support "complete <id>" command to toggle task completion in interactive mode
- **FR-010**: System MUST support "help" command to show available commands in interactive mode
- **FR-011**: System MUST support "exit" command to terminate the application in interactive mode
- **FR-012**: System MUST automatically show updated task list after every command (except help/exit) in interactive mode
- **FR-013**: System MUST handle errors gracefully with clear messages in interactive mode
- **FR-014**: System MUST maintain existing argparse subcommand functionality as fallback when arguments are provided
- **FR-015**: System MUST format task list output with columns: ID, Status ([ ]/[x]), Title, Description
- **FR-016**: System MUST generate unique IDs for each task automatically
- **FR-017**: System MUST store all data in memory only (no file or database persistence)

### Key Entities

- **Task**: Represents a single todo item with attributes: id (auto-incrementing integer), title (string), description (string), completed (boolean)
- **TodoList**: Manages a collection of Task objects, handles ID generation, and provides operations for adding, updating, deleting, and marking tasks

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can start the interactive REPL mode and see the welcome message within 2 seconds of running the application with no arguments
- **SC-002**: Users can add a new task with title and description in under 5 seconds in the interactive mode
- **SC-003**: Users can view all tasks with clear completion status indicators in a well-formatted output within 2 seconds
- **SC-004**: Users can update task title or description by ID with immediate reflection in the task list within 3 seconds
- **SC-005**: Users can delete a task by ID and confirm it's removed from the list within 3 seconds
- **SC-006**: Users can mark a task as complete or incomplete by ID with immediate status change within 2 seconds
- **SC-007**: 95% of user interactions in the interactive mode result in successful completion of the intended task (add, update, delete, complete)
- **SC-008**: Application demonstrates all core features smoothly during a 2-minute hackathon presentation using the interactive REPL interface
- **SC-009**: Users can exit the application cleanly with "Goodbye!" message within 1 second of typing "exit"
- **SC-010**: Application maintains backward compatibility with existing CLI subcommands when arguments are provided