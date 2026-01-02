# Implementation Plan: Todo App

**Branch**: `001-todo-app` | **Date**: 2025-06-13 | **Spec**: [link to spec.md]
**Input**: Feature specification from `/specs/001-todo-app/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implementation of a simple in-memory command-line Todo application in Python that allows users to manage tasks through both argparse subcommands and an interactive menu. The application will follow all constitution principles including Python 3.13+ standards, clean project structure, type hints, docstrings, and standard library dependencies only.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: argparse (standard library), dataclasses (standard library)
**Storage**: In-memory only (N/A for persistent storage)
**Testing**: Manual testing based on success criteria (no automated tests required for hackathon)
**Target Platform**: Cross-platform console application
**Project Type**: Single console application
**Performance Goals**: Fast response times for all operations (under 1 second)
**Constraints**: No external dependencies beyond Python standard library, all code in /src directory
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
specs/001-todo-app/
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

### Phase 1: Project setup and models (Task dataclass) - COMPLETE
- Created the project structure in /src
- Implemented the Task dataclass with id, title, description, and completed attributes
- Added type hints and docstrings following constitution requirements

### Phase 2: Core TodoList manager with all operations
- Implement the TodoList class that manages a collection of Task objects
- Add methods for add, update, delete, complete, incomplete, and find_by_id
- Implement auto-increment ID generation
- Add proper error handling for invalid IDs

### Phase 3: Argparse CLI subcommands implementation
- Create CLI handler using argparse
- Implement subcommands: add, list, update, delete, complete, incomplete
- Add proper argument parsing and validation
- Connect CLI commands to TodoList methods

### Phase 4: Interactive REPL menu mode
- Implement interactive menu loop as fallback when no arguments provided
- Create simple text menu with options (Add, List, Update, Delete, Complete, Exit)
- Handle user input and call appropriate TodoList methods

### Phase 5: Output formatting and error handling polish
- Format output cleanly with tables or aligned text
- Implement proper error messages for invalid inputs
- Ensure consistent formatting across both CLI and interactive modes

### Phase 6: README.md, QWEN.md, and final repo structure
- Create README.md with setup and usage instructions
- Update QWEN.md with project information
- Finalize repository structure and ensure all files are properly organized

## Generated Artifacts

- research.md: Key decisions and rationale for implementation choices
- data-model.md: Detailed data model for Task and TodoList entities
- quickstart.md: Usage guide for the Todo application
- contracts/cli-contracts.md: API contracts for CLI commands
- Updated QWEN.md: Added project-specific context for the AI assistant

## Key Design Decisions

1. **Data Model**: Using a dataclass for Task to keep it simple and clean as specified in requirements
2. **CLI Interface**: Using argparse for subcommands with an optional interactive mode as fallback
3. **ID Generation**: Simple auto-increment integer IDs managed by TodoList class
4. **Error Handling**: Clear, user-friendly error messages for invalid inputs
5. **Output Formatting**: Clean text-based output with [ ] and [x] indicators for completion status

## Testing Strategy

Manual testing based on success criteria:
- Add tasks with title and description
- List all tasks with proper formatting and completion status
- Update task title/description by ID
- Delete tasks by ID
- Mark tasks as complete/incomplete by ID
- Test both CLI subcommands and interactive mode
- Verify error handling for invalid inputs

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |