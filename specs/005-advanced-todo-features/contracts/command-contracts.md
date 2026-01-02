# CLI Command Contracts: Advanced Todo Features

## Command: due

### Purpose
Sets a due date for a specific task.

### Syntax
```
due <id> <date> [time]
```

### Parameters
- `id`: Task ID (integer)
- `date`: Date in format "YYYY-MM-DD" or natural language ("tomorrow", "next friday", etc.)
- `time`: Optional time in format "HH:MM" (24-hour format)

### Examples
```
due 1 2026-01-15          # Sets due date to January 15, 2026 at 00:00
due 1 2026-01-15 14:30    # Sets due date to January 15, 2026 at 14:30
due 1 tomorrow            # Sets due date to tomorrow at 00:00
due 1 next friday 10:00   # Sets due date to next Friday at 10:00
```

### Expected Behavior
- Updates the due date for the specified task
- Shows success message: "Set due date for task <id>"
- Shows error if task ID doesn't exist: "Task <id> not found"
- Shows error if date format is invalid: "Invalid date format. Use YYYY-MM-DD [HH:MM] or natural language like 'tomorrow'"

### Error Cases
- Invalid task ID: "Task <id> not found"
- Invalid date format: "Invalid date format. Use YYYY-MM-DD [HH:MM] or natural language like 'tomorrow'"
- Invalid time format: "Invalid time format. Use HH:MM (24-hour format)"

## Command: recurring

### Purpose
Sets a recurrence pattern for a specific task.

### Syntax
```
recurring <id> <pattern>
```

### Parameters
- `id`: Task ID (integer)
- `pattern`: One of "daily", "weekly", "monthly", "yearly", or "off"

### Examples
```
recurring 1 weekly      # Sets task to repeat weekly
recurring 1 daily       # Sets task to repeat daily
recurring 1 monthly     # Sets task to repeat monthly
recurring 1 yearly      # Sets task to repeat yearly
recurring 1 off         # Turns off recurrence for the task
```

### Expected Behavior
- Updates the recurrence pattern for the specified task
- Shows success message: "Set recurrence for task <id> to <pattern>" or "Turned off recurrence for task <id>"
- Shows error if task ID doesn't exist: "Task <id> not found"
- Shows error if pattern is invalid: "Invalid recurrence pattern. Use: daily, weekly, monthly, yearly, or off"

### Error Cases
- Invalid task ID: "Task <id> not found"
- Invalid pattern: "Invalid recurrence pattern. Use: daily, weekly, monthly, yearly, or off"

## Command: reminders

### Purpose
Displays all tasks that are overdue or due today.

### Syntax
```
reminders
```

### Parameters
- None

### Examples
```
reminders
```

### Expected Behavior
- Shows a formatted list of overdue and due-today tasks
- Format: "=== CURRENT REMINDERS ===\nTask <id> \"<title>\" is <status> (was due <date>)\n======================="

### Example Output
```
=== CURRENT REMINDERS ===
Task 1 "Submit report" is OVERDUE (was due yesterday)
Task 3 "Doctor appointment" is due today at 09:00
=======================
```

### Error Cases
- No reminders: "No reminders at this time."

## Integration with Existing Commands

### list Command Updates
The `list` command now includes:
- A "Due Date" column showing the due date or "---" if none
- A recurring indicator "[R]" for recurring tasks
- An overdue indicator "**[OVERDUE]**" prefix for overdue tasks

### complete Command Updates
When completing a recurring task:
- The original task is marked as complete
- A new task is created with the same properties but with the next due date based on the recurrence pattern
- Shows message: "Marked task <id> as complete\nAdded task <new_id>: <title> (new instance from recurring task)"

### Application Startup
On application startup, if there are any overdue or due-today tasks, a reminder banner is automatically displayed before the prompt.