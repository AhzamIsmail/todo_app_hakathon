# Tasks: Fix Task List Output Column Order

**Feature**: Fix Task List Output Column Order
**Branch**: `004-todo-organization-features`
**Spec**: [spec.md](spec.md)
**Plan**: [plan.md](plan.md)
**Created**: Tuesday, December 30, 2025

## Implementation Strategy

Fix the task list output column order to exactly match the desired sequence. Currently, when listing tasks, columns appear in wrong order (ID, Prio, Tags, Title, Description, Status). Required exact column order in list output: ID | PRIORITY | TAGS | TITLE | DESCRIPTION | STATUS.

## Dependencies

- Python 3.13+
- All code in `/src` directory
- Existing Todo functionality (add, list, update, delete, complete, interactive REPL, help, exit)

## Parallel Execution Examples

- N/A for this single-task feature

## Phase 1: Setup

- [X] T001 Verify current task list display functionality in src/main.py
- [X] T002 Identify the function that prints the task list (likely in TodoList.list_tasks() or a display function in main.py/cli)

## Phase 2: Implementation

- [X] T003 Update the task display function to reorder columns in the exact sequence: ID | PRIORITY | TAGS | TITLE | DESCRIPTION | STATUS
- [X] T004 Ensure header row shows: ID Prio Tags Title Description Status
- [X] T005 Implement proper alignment with fixed-width columns for each element
- [X] T006 Test that priority indicator shows [H] for high, [M] for medium, [L] for low (centered)
- [X] T007 Test that tags display as comma-separated in square brackets like [work, home] or [---] if none
- [X] T008 Test that status shows [x] for complete, [ ] for incomplete

## Phase 3: Integration and Testing

- [X] T009 Verify the fix applies to normal 'list' command output
- [X] T010 Verify the fix applies after every modifying command (auto list)
- [X] T011 Verify the fix applies to filtered/searched/sorted lists
- [X] T012 Test that when no tasks exist, it shows "No tasks yet. Add one with 'add'!"
- [X] T013 Run integration test to ensure no regression of existing functionality
- [X] T014 Update README if necessary to reflect the new display format