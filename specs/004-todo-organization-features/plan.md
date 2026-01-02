# Implementation Plan: Todo Organization & Usability Features

**Branch**: `004-todo-organization-features` | **Date**: Tuesday, December 30, 2025 | **Spec**: [link]
**Input**: Feature specification from `/specs/004-todo-organization-features/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implementation of Intermediate Level features (Organization & Usability) for the existing Basic Todo console app. This plan extends the existing in-memory command-line Todo application with priority levels, tags, search, filter, and sort capabilities while maintaining all existing functionality. The implementation follows Python 3.13+ standards with type hints, docstrings, and standard library dependencies only.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: Python standard library only (no external dependencies)
**Storage**: In-memory only (no files, no persistence)
**Testing**: Manual testing (no automated tests for this phase)
**Target Platform**: Cross-platform console application
**Project Type**: Single console application
**Performance Goals**: Fast response times (<2 seconds for search/filter/sort operations)
**Constraints**: No external dependencies beyond Python standard library, all code in /src directory, maintain existing functionality
**Scale/Scope**: Single user console application, no concurrent users expected

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- ✅ Python 3.13+ Standards: Using Python 3.13+ features exclusively
- ❌ **CONSTITUTION MISMATCH**: Current constitution.md file is for React/TypeScript app, but this is a Python console app
- ✅ Standard Library Only: Using only Python standard library modules (no external dependencies)
- ✅ In-Memory Storage: All data stored in memory only (no files/persistence)
- ✅ Project Structure: All code in /src directory as required
- ✅ Type Hints: Using proper type hints as required
- ✅ Docstrings: Including proper docstrings for functions and classes
- ✅ PEP8 Compliance: Following Python PEP8 standards

**GATE VIOLATION**: The constitution.md file does not match the current project type (Python console app vs React app). This needs to be addressed before proceeding.

## Project Structure

### Documentation (this feature)

```text
specs/004-todo-organization-features/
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
├── todo.py              # Task data model and TodoList business logic
├── cli.py               # CLI handler and interactive mode
└── main.py              # Main entry point
```

**Structure Decision**: Single project structure selected as this is a console application with a simple architecture. The code is organized into logical modules: todo.py for data models and business logic, cli.py for command-line interface, and main.py as the entry point.

## Phase-by-Phase Implementation Plan

### Phase 1: Extend data model (update Task with priority and tags fields)

- Update Task dataclass in `src/todo.py` to include priority (enum) and tags (list)
- Create Priority enum with HIGH, MEDIUM, LOW values
- Add default values for new fields (MEDIUM priority, empty tags list)
- Update TodoList class to handle the new fields in existing operations

### Phase 2: Extend TodoList with new methods for priority and tags management

- Add `set_task_priority(task_id, priority)` method to TodoList
- Add `add_task_tag(task_id, tag)` method to TodoList
- Add `remove_task_tag(task_id, tag)` method to TodoList
- Implement validation for priority values and tag format
- Ensure all methods return appropriate success/failure indicators

### Phase 3: Implement search, filter, and sort logic in TodoList

- Add `search_tasks(keyword)` method that searches in title and description
- Add `filter_tasks(filter_type, filter_value)` method for filtering by status/priority/tag
- Add `sort_tasks(sort_type)` method for sorting by priority or alphabetically
- Implement helper methods for each filtering and sorting option
- Ensure methods work with the existing task list without modifying it permanently

### Phase 4: Enhance interactive command parser with new commands

- Update the interactive REPL loop in `src/main.py` to handle new commands
- Add 'priority' command: `priority <id> <high|medium|low>`
- Add 'tag' command: `tag <id> add <tag1> [tag2...]` and `tag <id> remove <tag>`
- Add 'search' command: `search <keyword>`
- Add 'filter' command: `filter status <active|completed>`, `filter priority <high|medium|low>`, `filter tag <tag>`
- Add 'sort' command: `sort priority` or `sort alpha`
- Update 'list' command to support optional flags: `list --search <keyword>`, `list --filter <type> <value>`, `list --sort <type>`

### Phase 5: Update list output formatting to show priority and tags

- Modify the `list_tasks()` function in `src/main.py` to display priority indicators [H/M/L]
- Add tag display in the format [tag1 tag2] next to each task
- Ensure the formatting remains clean and readable
- Update the display format to show [status] [priority] [tags] ID: title (description)

### Phase 6: Update help menu with new commands documentation

- Update the `print_help()` function to include all new commands
- Organize commands by function (task management, organization, display)
- Provide clear usage examples for each command
- Ensure help text is consistent with the actual command syntax

### Phase 7: Polish error handling and user feedback for new features

- Add appropriate error messages for invalid inputs (e.g., invalid priority, non-existent tags)
- Ensure graceful handling of edge cases (empty search results, invalid task IDs)
- Provide clear feedback for successful operations
- Maintain consistency with existing error handling patterns

### Phase 8: Final integration testing and demo script in README

- Test all new features in combination with existing functionality
- Verify that existing commands still work as before
- Create a demo script showing the new features for judges
- Update README with examples of the new organization features

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| Constitution Mismatch | Current constitution is for React app but this is Python console app | Using Python-specific principles as defined in feature requirements |
