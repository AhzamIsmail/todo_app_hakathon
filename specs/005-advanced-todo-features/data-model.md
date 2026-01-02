# Data Model: Advanced Todo Features

## Task Entity

### Attributes
- **id**: `int` - Unique identifier for the task
- **title**: `str` - Task title
- **description**: `str` - Task description (default: "")
- **completed**: `bool` - Completion status (default: False)
- **priority**: `Priority` - Priority level (HIGH, MEDIUM, LOW) (default: MEDIUM)
- **tags**: `List[str]` - List of tags associated with the task (default: [])
- **due_date**: `Optional[datetime]` - Optional due date/time for the task (default: None)
- **recurrence**: `Optional[str]` - Recurrence pattern (daily, weekly, monthly, yearly) (default: None)

### Validation Rules
- `id` must be a positive integer
- `title` must not be empty
- `priority` must be one of the defined Priority enum values
- `tags` must be a list of strings
- `due_date` must be a valid datetime or None
- `recurrence` must be one of: "daily", "weekly", "monthly", "yearly", or None

### State Transitions
- A task can transition from incomplete to complete when marked as done
- When a recurring task is completed, a new instance is created with the next due date based on the recurrence pattern
- Due date can be set, updated, or cleared
- Recurrence pattern can be set, updated, or cleared

## Priority Enum

### Values
- **LOW**: "low"
- **MEDIUM**: "medium" (default)
- **HIGH**: "high"

## TodoList Entity

### Attributes
- **tasks**: `List[Task]` - Collection of Task objects
- **next_id**: `int` - The next available ID for new tasks

### Methods
- **add_task(title, description, priority, tags)**: `int` - Add a new task to the list
- **list_tasks()**: `List[Task]` - Get all tasks
- **update_task(task_id, title, description)**: `bool` - Update a task's title/description
- **delete_task(task_id)**: `bool` - Delete a task by ID
- **complete_task(task_id, completed)**: `bool` - Mark a task as complete/incomplete
- **set_task_priority(task_id, priority)**: `bool` - Set task priority
- **add_task_tag(task_id, tag)**: `bool` - Add a tag to a task
- **remove_task_tag(task_id, tag)**: `bool` - Remove a tag from a task
- **search_tasks(keyword)**: `List[Task]` - Search tasks by keyword
- **filter_tasks(filter_type, filter_value)**: `List[Task]` - Filter tasks by criteria
- **sort_tasks(sort_type, reverse)**: `List[Task]` - Sort tasks by criteria
- **set_due_date(task_id, date_str)**: `bool` - Set due date for a task
- **set_recurring(task_id, rule)**: `bool` - Set recurrence pattern for a task
- **check_reminders()**: `List[Task]` - Get tasks that are overdue or due today
- **calculate_next_date(current_due, rule)**: `datetime | None` - Calculate next occurrence date

## Reminder Entity (Virtual)

### Attributes
- **task**: `Task` - The task that needs reminding
- **message**: `str` - The reminder message
- **is_overdue**: `bool` - Whether the reminder is for an overdue task
- **is_due_today**: `bool` - Whether the reminder is for a task due today

## CLI Command Entity

### Commands
- **due <id> <date> [time]** - Set due date for a task
- **recurring <id> <pattern>** - Set recurrence pattern for a task
- **reminders** - Show current reminders