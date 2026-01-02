# Research Summary: Todo App Interactive REPL Implementation

## Decision: Command Parsing Strategy
**Rationale**: Using simple string splitting for parsing interactive commands as specified in the requirements ("keep command parsing simple with string split")
**Alternatives considered**:
- Regular expressions (rejected - unnecessarily complex for this simple application)
- Advanced parsing libraries (rejected - violates "no external dependencies" constraint)
- Custom parser (rejected - simple split() is sufficient for the required commands)

## Decision: Interactive Mode Default Behavior
**Rationale**: Interactive mode will be the default when no arguments are provided, with argparse subcommands as fallback when arguments are present
**Alternatives considered**:
- Optional flag to enter interactive mode (rejected - specification clearly states "when run with no arguments" should start interactive mode)
- Always start in interactive mode (rejected - would break backward compatibility with CLI subcommands)

## Decision: Multi-word Title/Description Handling
**Rationale**: For 'add' command, first argument after 'add' will be title, everything else will be description (allowing spaces)
For 'update' command, after ID, if two more arguments exist, first is title and second is description; if one, determine if it's title or description based on content
**Alternatives considered**:
- Quoted strings for titles/descriptions (rejected - would require more complex parsing)
- Fixed position arguments (rejected - less flexible for user)

## Decision: Location of Interactive Loop Code
**Rationale**: The interactive loop will be implemented in a separate function in the cli.py module, called from main.py
**Alternatives considered**:
- All in main.py (rejected - would make main.py too complex)
- Separate interactive.py module (rejected - unnecessary complexity for this feature)

## Decision: Task List Table Formatting
**Rationale**: Using fixed-width columns with truncation for long titles/descriptions to maintain alignment
ID: 4 chars, Status: 4 chars, Title: 20 chars, Description: remaining space
**Alternatives considered**:
- Dynamic column widths (rejected - harder to maintain alignment)
- External table libraries (rejected - violates "no external dependencies" constraint)

## Decision: ID Generation Strategy
**Rationale**: Simple auto-increment integer IDs managed by the TodoList class, starting from 1
**Alternatives considered**:
- UUIDs (rejected - unnecessarily complex for this simple application)
- Random integers (rejected - potential for collisions and not sequential)