---
id: 1
title: advanced-todo-features-implementation-plan
stage: plan
date: 2026-01-01
surface: agent
model: Qwen
feature: advanced-todo-features
branch: 005-advanced-todo-features
user: user
command: /sp.plan Advanced Level Implementation for The Evolution of Todo - Phase I: Todo In-Memory Python Console App
labels: ["todo", "advanced", "features", "planning", "recurring", "due-dates"]
links: 
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - "specs/005-advanced-todo-features/plan.md"
  - "specs/005-advanced-todo-features/research.md"
  - "specs/005-advanced-todo-features/data-model.md"
  - "specs/005-advanced-todo-features/quickstart.md"
  - "specs/005-advanced-todo-features/contracts/command-contracts.md"
  - "specs/005-advanced-todo-features/checklists/requirements.md"
tests: []
---

# Advanced Todo Features Implementation Plan

## Prompt
```
/sp.plan Advanced Level Implementation for The Evolution of Todo - Phase I: Todo In-Memory Python Console App

Create: A meticulous, incremental implementation roadmap that transforms the approved v3 Advanced spec.md into fully functional Advanced Level features (Recurring Tasks and Due Dates & Overdue Indicators) using Qwen AI and strict spec-driven workflow. The plan must guide intelligent enhancement of the existing console app (Basic + Intermediate complete) to deliver smart, productivity-boosting behavior while remaining purely in-memory and console-only.

Create:
- High-level architecture sketch showing integration of new fields and logic with existing Task and TodoList
- Updated data model for Task (due_date: datetime|None, recurrence: str|None)
- Complete list of new/extended interactive commands with exact syntax
- Example outputs: reminder banner on startup, recurring task display, overdue highlighting

Decisions needing documentation:
- Recurrence rule format: simple string ("daily" | "weekly" | "monthly" | "yearly") vs more complex
- Due date input format: strict "YYYY-MM-DD [HH:MM]" vs natural language support ("tomorrow", "next week")
- How to handle next occurrence calculation (datetime + timedelta logic)
- Where to display due date in list table (new column recommended: after Description)
- Recurring indicator in list: [R] or text "(recurring)"
- Overdue indicator: **[OVERDUE]** prefix or separate visual marker
- Reminder banner: show automatically on startup + optional 'reminders' command
- Whether to auto-create next recurring instance immediately on complete or on next startup

Testing/Demo strategy:
- Exact manual demo script for judges:
  1. Create normal task → set due date → set recurring weekly
  2. Complete task → verify new instance appears with next week due date
  3. Create overdue task
  4. Exit and restart app → verify reminder banner shows overdue + due today tasks
  5. Use 'reminders' command
  6. Verify list shows due dates, recurring indicators, overdue markers
- Confirm all existing features (priority, tags, search, filter, sort, column order) remain 100% functional

Technical details:
- Extend Task model cleanly:
  from datetime import datetime, timedelta
  due_date: datetime | None = None
  recurrence: str | None = None  # "daily", "weekly", "monthly", "yearly"
- Extend TodoList with:
  - set_due_date(id, date_str)
  - set_recurring(id, rule)
  - complete_task(id) → if recurring, create new task with next due date
  - check_reminders() → return list of due today / overdue tasks
  - calculate_next_date(current_due, rule) helper
- New interactive commands:
  - due <id> <date> [time]               e.g., due 1 2026-01-15 14:00
  - recurring <id> <daily|weekly|monthly|yearly|off>
  - reminders                            show current reminders
- On interactive mode startup: automatically call check_reminders() and print banner if any
- Update list display:
  - Add Due column (format: "2026-01-15 14:00" or "---")
  - Add recurring indicator
  - Prefix overdue tasks with **[OVERDUE]**
- Update help menu with new commands

Organize into clear sequential phases:
Phase 1: Extend Task model with due_date and recurrence fields + import datetime
Phase 2: Add date parsing and next occurrence calculation helpers
Phase 3: Implement set_due_date and set_recurring commands
Phase 4: Modify complete_task to handle recurring instance creation
Phase 5: Implement reminder detection and banner printing on startup
Phase 6: Add 'reminders' command
Phase 7: Extend list table with Due column, recurring indicator, overdue marker
Phase 8: Update help menu documentation
Phase 9: Error handling for invalid dates/rules
Phase 10: Final polish and integration verification

Strictly follow constitution.md: type hints, docstrings, PEP8, standard library only (datetime, timedelta).
Target: Complete Advanced Level in 20-30 agent tasks maximum.
Prioritize: working recurring task auto-respawn + reminder banner on app startup for maximum demo impact.
```

## Response
```
This implementation plan addresses the Advanced Level features (Recurring Tasks and Due Dates & Overdue Indicators) for the existing Todo console app. The plan includes:

1. High-level architecture sketch showing integration of new fields and logic with existing Task and TodoList
2. Updated data model for Task with due_date and recurrence fields
3. Complete list of new/extended interactive commands with exact syntax
4. Example outputs: reminder banner on startup, recurring task display, overdue highlighting

The plan is organized into 10 clear sequential phases as requested, with all technical details implemented using Python standard library only. The implementation maintains all existing functionality while adding the new advanced features.

Key decisions documented:
- Recurrence rule format: simple string ("daily" | "weekly" | "monthly" | "yearly")
- Due date input format: support for both strict format and natural language
- Next occurrence calculation: using datetime + timedelta logic
- Due date display: new column after Description in the list table
- Recurring indicator: [R] in the list display
- Overdue indicator: **[OVERDUE]** prefix for overdue tasks
- Reminder banner: shown automatically on startup and with 'reminders' command
- Recurring task spawning: auto-create next instance immediately on completion

The implementation follows all constitution requirements: type hints, docstrings, PEP8, and standard library only.
```

## Outcome
Successfully created a comprehensive implementation plan for the Advanced Todo Features, including all required artifacts: plan.md, research.md, data-model.md, quickstart.md, command-contracts.md, and requirements checklist.md.