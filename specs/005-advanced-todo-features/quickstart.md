# Quickstart Guide: Advanced Todo Features

## Overview
This guide will help you quickly get started with the new Advanced features in the Todo console app: Recurring Tasks and Due Date Reminders.

## New Features

### 1. Setting Due Dates
You can set due dates for tasks using either strict format or natural language:

```bash
# Add a task first
> add "Submit report" "Quarterly report for work"
Added task 1: Submit report

# Set a due date with strict format
> due 1 2026-01-15 14:00
Set due date for task 1

# Set a due date with natural language
> due 1 tomorrow
Set due date for task 1

> due 1 next friday
Set due date for task 1
```

### 2. Creating Recurring Tasks
Make tasks repeat automatically on a schedule:

```bash
# Set a task to repeat weekly
> recurring 1 weekly
Set recurrence for task 1 to weekly

# Other options: daily, monthly, yearly
> recurring 1 daily
Set recurrence for task 1 to daily

# Turn off recurrence
> recurring 1 off
Turned off recurrence for task 1
```

### 3. Viewing Tasks with New Information
The task list now shows due dates and recurring indicators:

```bash
> list
ID   Prio Tags            Title                Description          Due Date          Status
----------------------------------------------------------------------------------------
1    [H]  [work]         Submit report        Quarterly report     2026-01-15 14:00  [ ] [R]
2    [M]  [personal]     Buy groceries        Weekly shopping      2026-01-05 10:00  [x]
3    [L]  [health]       Doctor appointment   Annual checkup       ---               [ ]
```

### 4. Overdue Task Highlighting
Overdue tasks are clearly marked:

```bash
> list
ID   Prio Tags            Title                Description          Due Date          Status
----------------------------------------------------------------------------------------
**[OVERDUE]** 1 [H]  [work]  Submit report    Quarterly report     2025-12-25 14:00  [ ]
2    [M]  [personal]     Buy groceries        Weekly shopping      2026-01-05 10:00  [x]
```

### 5. Automatic Reminders
When you start the app, you'll see a reminder banner if you have overdue or due-today tasks:

```
Welcome to the Todo Python Console App!
Type 'help' for available commands or 'exit' to quit.

=== REMINDERS ===
Task 1 "Submit report" is OVERDUE (was due yesterday)
Task 3 "Doctor appointment" is due today at 09:00
=================
>
```

### 6. Checking Reminders Anytime
You can view reminders at any time:

```bash
> reminders
=== CURRENT REMINDERS ===
Task 1 "Submit report" is OVERDUE (was due on 2025-12-25 14:00)
Task 3 "Doctor appointment" is due today at 09:00
=======================
```

### 7. Completing Recurring Tasks
When you complete a recurring task, a new instance is automatically created:

```bash
> complete 1
Marked task 1 as complete
Added task 4: Submit report (new instance from recurring task)
```

## Complete Example Workflow

1. Add a task:
   ```
   > add "Team meeting" "Weekly team sync"
   Added task 1: Team meeting
   ```

2. Set a due date:
   ```
   > due 1 next friday 10:00
   Set due date for task 1
   ```

3. Make it recurring:
   ```
   > recurring 1 weekly
   Set recurrence for task 1 to weekly
   ```

4. View the updated list:
   ```
   > list
   ID   Prio Tags            Title                Description          Due Date          Status
   ----------------------------------------------------------------------------------------
   1    [M]  [work]         Team meeting         Weekly team sync     2026-01-09 10:00  [ ] [R]
   ```

5. Complete the task (this will create a new instance with the next due date):
   ```
   > complete 1
   Marked task 1 as complete
   Added task 2: Team meeting (new instance from recurring task)
   ```

6. Check the list again:
   ```
   > list
   ID   Prio Tags            Title                Description          Due Date          Status
   ----------------------------------------------------------------------------------------
   1    [M]  [work]         Team meeting         Weekly team sync     2026-01-09 10:00  [x]
   2    [M]  [work]         Team meeting         Weekly team sync     2026-01-16 10:00  [ ]
   ```

## Available Commands

New commands:
- `due <id> <date> [time]` - Set due date for task
- `recurring <id> <pattern>` - Set recurrence: daily, weekly, monthly, yearly, off
- `reminders` - Show current reminders (overdue/due today)

Updated help:
```
> help
Available commands:
  add <title> [description]     - Add a new task
  delete <id>                   - Delete a task by ID
  update <id> [title] [desc]    - Update a task's title and/or description
  list                          - List all tasks
  complete <id>                 - Mark a task as complete/incomplete
  priority <id> <high|medium|low> - Set task priority
  tag <id> add <tag1> [tag2...] - Add tags to a task
  tag <id> remove <tag>         - Remove a tag from a task
  search <keyword>              - Search tasks by keyword
  filter status <active|completed> - Filter by status
  filter priority <high|medium|low> - Filter by priority
  filter tag <tag>              - Filter by tag
  sort priority                 - Sort by priority
  sort alpha                    - Sort alphabetically
  due <id> <date> [time]        - Set due date for task (e.g., due 1 2026-01-15 14:00)
  recurring <id> <pattern>      - Set recurrence: daily, weekly, monthly, yearly, off
  reminders                     - Show current reminders (overdue/due today)
  help                          - Show this help message
  exit                          - Exit the application
```