# API Contracts: Todo Organization & Usability Features

## Interactive Command Contracts

### Priority Commands
```
Command: priority <task_id> <priority_level>
Description: Set the priority level of a task
Parameters:
  - task_id: Integer ID of the task
  - priority_level: One of "high", "medium", "low"
Returns: Success message or error if task not found
Example: "priority 1 high" -> "Set task 1 priority to high"
```

### Tag Commands
```
Command: tag <task_id> add <tag1> [tag2...]
Description: Add one or more tags to a task
Parameters:
  - task_id: Integer ID of the task
  - tags: One or more tag strings to add
Returns: Success message or error if task not found
Example: "tag 1 add work urgent" -> "Added tags 'work', 'urgent' to task 1"

Command: tag <task_id> remove <tag>
Description: Remove a tag from a task
Parameters:
  - task_id: Integer ID of the task
  - tag: Tag string to remove
Returns: Success message or error if task/tag not found
Example: "tag 1 remove work" -> "Removed tag 'work' from task 1"
```

### Search Command
```
Command: search <keyword>
Description: Search tasks by keyword in title or description
Parameters:
  - keyword: String to search for
Returns: List of matching tasks or "No matching tasks found"
Example: "search meeting" -> List of tasks containing "meeting"
```

### Filter Commands
```
Command: filter status <active|completed>
Description: Filter tasks by completion status
Parameters:
  - status: Either "active" or "completed"
Returns: List of tasks matching the status
Example: "filter status active" -> List of active tasks

Command: filter priority <high|medium|low>
Description: Filter tasks by priority level
Parameters:
  - priority: One of "high", "medium", "low"
Returns: List of tasks matching the priority
Example: "filter priority high" -> List of high priority tasks

Command: filter tag <tag>
Description: Filter tasks by tag
Parameters:
  - tag: Tag string to filter by
Returns: List of tasks with the specified tag
Example: "filter tag work" -> List of tasks tagged with "work"
```

### Sort Commands
```
Command: sort priority
Description: Sort tasks by priority (high to low)
Returns: List of tasks sorted by priority
Example: "sort priority" -> List of tasks sorted by priority

Command: sort alpha
Description: Sort tasks alphabetically by title
Returns: List of tasks sorted alphabetically
Example: "sort alpha" -> List of tasks sorted alphabetically
```

### Enhanced List Command
```
Command: list [--search <keyword>] [--filter <type> <value>] [--sort <type>]
Description: List tasks with optional search, filter, and sort
Parameters (optional):
  - --search: Keyword to search for
  - --filter: Type and value to filter by (status/active, priority/high, tag/work, etc.)
  - --sort: Type to sort by (priority, alpha)
Returns: List of tasks matching criteria
Examples:
  - "list --search meeting" -> Active tasks containing "meeting"
  - "list --filter priority high" -> High priority tasks
  - "list --sort alpha" -> Tasks sorted alphabetically
```

## Internal API Contracts

### TodoList Class Methods
```
Method: set_task_priority(task_id: int, priority: Priority) -> bool
Description: Set the priority of a task by ID
Parameters:
  - task_id: Integer ID of the task
  - priority: Priority enum value (HIGH, MEDIUM, LOW)
Returns: True if successful, False if task not found
```

```
Method: add_task_tag(task_id: int, tag: str) -> bool
Description: Add a tag to a task by ID
Parameters:
  - task_id: Integer ID of the task
  - tag: String tag to add
Returns: True if successful, False if task not found
```

```
Method: remove_task_tag(task_id: int, tag: str) -> bool
Description: Remove a tag from a task by ID
Parameters:
  - task_id: Integer ID of the task
  - tag: String tag to remove
Returns: True if successful, False if task not found or tag not on task
```

```
Method: search_tasks(keyword: str) -> List[Task]
Description: Search tasks by keyword in title or description
Parameters:
  - keyword: String to search for
Returns: List of Task objects matching the keyword
```

```
Method: filter_tasks(filter_type: FilterType, filter_value) -> List[Task]
Description: Filter tasks by specified criteria
Parameters:
  - filter_type: Enum indicating filter type (STATUS, PRIORITY, TAG)
  - filter_value: Value to filter by
Returns: List of Task objects matching the criteria
```

```
Method: sort_tasks(sort_type: SortType) -> List[Task]
Description: Sort tasks by specified criteria
Parameters:
  - sort_type: Enum indicating sort type (PRIORITY, ALPHA)
Returns: List of Task objects sorted accordingly
```