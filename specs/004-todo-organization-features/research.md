# Research: Todo Organization & Usability Features

## Decision: Constitution Mismatch Resolution
**Rationale**: The current constitution.md file is for a React/TypeScript app, but our project is a Python console app. We need to follow Python-specific principles for this implementation.

**Decision**: For this feature implementation, we will follow Python best practices as specified in the feature requirements:
- Use Python 3.13+ standards
- Follow PEP8 coding standards
- Use type hints for all functions and methods
- Include proper docstrings
- Use only standard library dependencies
- Keep all code in the /src folder

**Alternatives considered**:
- Update constitution.md to be Python-specific (rejected - might affect other features)
- Follow React constitution anyway (rejected - not applicable to Python project)

## Decision: Priority Representation
**Rationale**: Need to decide how to represent priority levels in the Task model.

**Decision**: Use an Enum for priority levels to ensure type safety and prevent invalid values.

**Alternatives considered**:
- String values (rejected - no validation, prone to typos)
- Integer values (rejected - less readable)
- Enum (selected - type-safe, readable, prevents invalid values)

## Decision: Tags Storage
**Rationale**: Need to decide how to store tags for tasks.

**Decision**: Use a list of strings (List[str]) to allow multiple tags per task while maintaining order and allowing duplicates if needed.

**Alternatives considered**:
- Set of strings (rejected - would prevent duplicates and lose order)
- List of strings (selected - allows multiple tags, maintains order, allows duplicates if needed)

## Decision: Command Design
**Rationale**: Need to decide between separate commands or combined commands for setting properties.

**Decision**: Use separate commands for each functionality to keep the command structure simple and intuitive.

**Alternatives considered**:
- Separate commands (e.g., priority <id> <level>, tag <id> add <tag>) (selected - simpler parsing, intuitive)
- Combined commands (e.g., set <id> priority <level>) (rejected - more complex parsing)

## Decision: Search Implementation
**Rationale**: Need to decide how to implement search functionality.

**Decision**: Use simple substring matching in both title and description fields, case-insensitive.

**Alternatives considered**:
- Simple substring matching (selected - meets requirements, simple to implement)
- Regular expressions (rejected - overkill for basic search)
- Full-text search (rejected - too complex for this phase)

## Decision: Filter and Sort Implementation
**Rationale**: Need to decide how to implement filter and sort functionality.

**Decision**: Enhance the 'list' command with optional flags to apply filters and sorting.

**Alternatives considered**:
- Separate commands for each filter/sort (e.g., filter-priority, sort-alpha) (rejected - too many commands)
- Enhanced 'list' command with flags (selected - intuitive, follows Unix conventions)

## Decision: Display Format for Priority and Tags
**Rationale**: Need to decide how to display priority and tags in the task list.

**Decision**: Show priority as [H]/[M]/[L] indicators and tags as [tag1 tag2] in the task display.

**Alternatives considered**:
- Text indicators (e.g., "HIGH") (rejected - takes more space)
- Letter indicators [H/M/L] (selected - compact, clear)