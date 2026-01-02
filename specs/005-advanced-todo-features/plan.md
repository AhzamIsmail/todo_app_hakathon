# Implementation Plan: Advanced Todo Features - Recurring Tasks and Due Date Reminders

## Overview
This plan outlines the implementation of Advanced Level features (Recurring Tasks and Due Dates & Overdue Indicators) for the existing Todo console app. The implementation will extend the current functionality while maintaining all existing features.

## Technical Context
- **Current Architecture**: Python console app with in-memory storage
- **Current Components**: `todo.py` (data models and business logic), `main.py` (interactive CLI), `cli.py` (CLI handler)
- **Extension Points**: Task data model, TodoList business logic, interactive command parsing
- **Constraints**: Use only Python standard library, maintain backward compatibility, follow existing code style

## Constitution Check
- ✅ All code will use type hints as per constitution
- ✅ All functions/methods will have docstrings
- ✅ Code will follow PEP8 standards
- ✅ Implementation will be modular and maintainable
- ✅ All source code will be in /src folder
- ✅ Existing functionality will not be broken

## Implementation Phases

### Phase 1: Extend Task Model
- Extend Task dataclass with `due_date: datetime | None = None` and `recurrence: str | None = None`
- Import necessary datetime modules
- Update `__post_init__` method if needed

### Phase 2: Add Date Parsing and Calculation Helpers
- Implement date parsing function to handle both strict format ("YYYY-MM-DD HH:MM") and natural language ("tomorrow", "next week")
- Implement `calculate_next_date(current_due, rule)` helper function
- Handle various recurrence patterns (daily, weekly, monthly, yearly)

### Phase 3: Implement Due Date and Recurrence Commands
- Add `set_due_date(id, date_str)` method to TodoList
- Add `set_recurring(id, rule)` method to TodoList
- Implement proper error handling for invalid dates and recurrence patterns

### Phase 4: Modify Complete Task Logic
- Enhance `complete_task(id)` method to handle recurring tasks
- When a recurring task is completed, create a new instance with the next due date
- Maintain the original task as a template with the recurrence rule

### Phase 5: Implement Reminder Detection and Banner
- Add `check_reminders()` method to TodoList to identify overdue and due-today tasks
- Modify interactive mode startup to automatically show reminder banner
- Format reminder messages appropriately

### Phase 6: Add 'reminders' Command
- Implement the 'reminders' command in the interactive CLI
- Display current reminders (overdue and due-today tasks) when command is used

### Phase 7: Extend Task List Display
- Update `list_tasks()` function to include Due Date column
- Add recurring task indicator ([R] or similar)
- Add overdue task highlighting (**[OVERDUE]** prefix or similar)
- Maintain existing column order while adding new information

### Phase 8: Update Help Documentation
- Add new commands to the help menu
- Ensure help text is clear and comprehensive

### Phase 9: Error Handling
- Implement proper error handling for invalid dates
- Handle invalid recurrence patterns
- Provide clear error messages to users

### Phase 10: Integration Verification
- Test all new features work together
- Verify all existing functionality remains intact
- Perform end-to-end testing of the demo scenario

## Key Decisions Documented

### 1. Recurrence Rule Format
- **Decision**: Use simple string format ("daily", "weekly", "monthly", "yearly")
- **Rationale**: Simple format is easier to implement and understand
- **Alternatives considered**: Complex recurrence rules (e.g., "every 2nd Tuesday"), but rejected for complexity

### 2. Due Date Input Format
- **Decision**: Support both strict format ("YYYY-MM-DD [HH:MM]") and natural language ("tomorrow", "next week")
- **Rationale**: Natural language makes the app more user-friendly
- **Alternatives considered**: Strict format only, but rejected as less user-friendly

### 3. Next Occurrence Calculation
- **Decision**: Use datetime + timedelta logic for calculation
- **Rationale**: Standard library approach that's reliable and predictable
- **Alternatives considered**: More complex date libraries, but standard library is sufficient

### 4. Due Date Display Location
- **Decision**: Add new "Due Date" column after Description in the list table
- **Rationale**: Maintains readability while adding important information
- **Alternatives considered**: Adding to description field, but would clutter display

### 5. Recurring Indicator
- **Decision**: Use [R] indicator in the list display
- **Rationale**: Clear, concise indicator that doesn't take much space
- **Alternatives considered**: "(recurring)" text, but takes more space

### 6. Overdue Indicator
- **Decision**: Use **[OVERDUE]** prefix for overdue tasks
- **Rationale**: Highly visible indicator that draws attention to urgent tasks
- **Alternatives considered**: Different colors, but console app doesn't support colors

### 7. Reminder Banner
- **Decision**: Show automatically on startup + optional 'reminders' command
- **Rationale**: Provides immediate value to users when they open the app
- **Alternatives considered**: Only manual command, but automatic reminder is more useful

### 8. Recurring Task Spawning
- **Decision**: Auto-create next recurring instance immediately on complete
- **Rationale**: Provides immediate feedback and ensures continuity of recurring tasks
- **Alternatives considered**: Create on next startup, but could lead to missed tasks

## Testing/Demo Strategy

### Manual Demo Script for Judges:
1. Create normal task → set due date → set recurring weekly
2. Complete task → verify new instance appears with next week due date
3. Create overdue task
4. Exit and restart app → verify reminder banner shows overdue + due today tasks
5. Use 'reminders' command
6. Verify list shows due dates, recurring indicators, overdue markers

### Verification Steps:
- Confirm all existing features (priority, tags, search, filter, sort, column order) remain 100% functional
- Test all new commands work as expected
- Verify error handling for invalid inputs
- Ensure proper display formatting in all scenarios

## Technical Implementation Details

### Extended Task Model:
```python
from dataclasses import dataclass
from typing import List, Optional
from enum import Enum
from datetime import datetime, timedelta

@dataclass
class Task:
    # ... existing fields ...
    due_date: Optional[datetime] = None  # Optional due date/time
    recurrence: Optional[str] = None     # Recurrence pattern: daily, weekly, monthly, yearly
```

### New TodoList Methods:
- `set_due_date(id, date_str)` - Parse and set due date for a task
- `set_recurring(id, rule)` - Set recurrence pattern for a task
- `check_reminders()` - Identify overdue and due-today tasks
- `calculate_next_date(current_due, rule)` - Helper to calculate next occurrence

### New Interactive Commands:
- `due <id> <date> [time]` - Set due date for a task
- `recurring <id> <pattern>` - Set recurrence pattern for a task
- `reminders` - Show current reminders

## Success Criteria
- ✅ Users can set due dates for tasks using both specific date formats and natural language expressions
- ✅ When a recurring task is completed, a new instance is automatically created with the correct next due date
- ✅ On application startup, users see a clear reminder banner showing all tasks due today or overdue
- ✅ All existing functionality continues to work without degradation after implementing the new features