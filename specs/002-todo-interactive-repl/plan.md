# Implementation Plan: Todo App Interactive REPL Interface

**Branch**: `002-todo-interactive-repl` | **Date**: 2025-06-13 | **Spec**: [link to spec.md](./spec.md)
**Input**: Feature specification from `/specs/002-todo-interactive-repl/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implementation of a polished interactive REPL mode as the primary interface for the Todo application. When run with no arguments, the application will start an interactive command loop with a welcome message, instructions, and a prompt. The REPL will support simple commands for adding, listing, updating, deleting, and completing tasks. The application will maintain backward compatibility with existing argparse subcommands when arguments are provided. The implementation follows all constitution principles including Python 3.13+ standards, clean project structure, type hints, docstrings, and standard library dependencies only.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: argparse (standard library), dataclasses (standard library)
**Storage**: In-memory only (N/A for persistent storage)
**Testing**: Manual testing based on success criteria (no automated tests required for hackathon)
**Target Platform**: Cross-platform console application
**Project Type**: Single console application
**Performance Goals**: Fast response times for all operations (under 2 seconds for any operation)
**Constraints**: No external dependencies beyond Python standard library, all code in /src directory, in-memory only storage
**Scale/Scope**: Single user console application, no concurrent users expected

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- ✅ Python 3.13+ Standards: Using Python 3.13+ features exclusively
- ✅ Clean Project Structure: Code will be in /src directory with proper modules
- ✅ Code Quality and Style: Type hints and Google-style docstrings mandatory
- ✅ Data Model Design: Task dataclass and TodoList class implementation
- ✅ Command-Line Interface: Using argparse for subcommands and interactive mode
- ✅ In-Memory Only Persistence: No file or database persistence
- ✅ Error Handling: Graceful handling of invalid inputs and edge cases
- ✅ Standard Library Dependencies Only: No external packages
- ✅ Best Practices: Following all best practices from constitution
- ✅ Hackathon Goal Focus: Simple, demonstrable implementation

## Project Structure

### Documentation (this feature)

```text
specs/002-todo-interactive-repl/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
src/
├── __init__.py
├── main.py              # Main entry point with if __name__ == "__main__" guard
├── todo.py              # Task dataclass and TodoList class implementation
└── cli.py               # CLI handler with argparse and interactive mode
```

**Structure Decision**: Single project structure selected as this is a console application with a simple architecture. The code is organized into logical modules: todo.py for data models and business logic, cli.py for command-line interface, and main.py as the entry point.

## Implementation Phases

### Phase 1: Refine models if needed (Task dataclass, TodoList methods)
- Review existing Task dataclass and TodoList class implementation
- Add any missing methods needed for the interactive REPL functionality
- Ensure all required operations (add, update, delete, complete, list) are supported

### Phase 2: Implement or improve argparse subcommands
- Ensure existing argparse subcommands work perfectly as fallback
- Verify all subcommands (add, list, update, delete, complete, incomplete) function correctly
- Test backward compatibility with existing CLI usage

### Phase 3: Build the interactive REPL loop with command dispatcher
- Create the main interactive loop in cli.py
- Implement command parsing using simple string split
- Create a command dispatcher to route commands to appropriate handlers

### Phase 4: Implement command handlers
- Implement handlers for all interactive commands: add, list, update, delete, complete, help, exit
- Handle argument parsing for each command type
- Implement proper error handling for invalid inputs

### Phase 5: Add auto-list-after-action and polished output formatting
- Ensure the task list is automatically displayed after modifying commands
- Implement clean, aligned output formatting with [ ] and [x] indicators
- Format the task list as a clean table with proper column alignment

### Phase 6: Modify main.py entry point
- Update main.py to detect when no arguments are provided
- Call the interactive REPL when no arguments are present
- Maintain argparse functionality when arguments are provided

### Phase 7: Final polish
- Add welcome and goodbye messages as specified
- Implement clean help menu with all commands and descriptions
- Ensure error messages are clear and user-friendly

### Phase 8: Update documentation
- Update README.md with usage instructions for both interactive and CLI modes
- Add demo script for judges to verify all functionality

## Generated Artifacts

- research.md: Key decisions and rationale for implementation choices
- data-model.md: Detailed data model for Task and TodoList entities
- quickstart.md: Usage guide for the Todo application with interactive REPL
- contracts/cli-contracts.md: API contracts for CLI commands
- Updated QWEN.md: Added project-specific context for the AI assistant

## Key Design Decisions

1. **Command Parsing**: Using simple string splitting for parsing interactive commands to keep implementation simple and meet requirements
2. **Interactive Mode Default**: Interactive mode will be the default when no arguments are provided, maintaining backward compatibility with CLI subcommands
3. **Output Formatting**: Using fixed-width columns with truncation to maintain alignment in the task list table
4. **ID Generation**: Simple auto-increment integer IDs managed by TodoList class
5. **Error Handling**: Clear, user-friendly error messages for invalid inputs

## Testing Strategy

Manual testing based on success criteria:
- Start interactive mode with no arguments and verify welcome message
- Add tasks with title and description in interactive mode
- List all tasks with proper formatting and completion status
- Update task title/description by ID in interactive mode
- Delete tasks by ID in interactive mode
- Mark tasks as complete/incomplete by ID in interactive mode
- Verify help command shows all available commands
- Verify exit command terminates the application cleanly
- Test backward compatibility with CLI subcommands when arguments provided
- Verify error handling for invalid inputs in interactive mode

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |
