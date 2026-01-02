# API Contracts: Todo App

## CLI Commands

### Add Task
- **Command**: `todo add --title <title> --description <description>`
- **Parameters**:
  - `--title` (required): Task title (string)
  - `--description` (optional): Task description (string)
- **Output**: Task added successfully with ID
- **Error cases**: Title is empty or None

### List Tasks
- **Command**: `todo list`
- **Parameters**: None
- **Output**: Formatted table of all tasks with ID, status, title, and description
- **Error cases**: None (shows empty list if no tasks)

### Update Task
- **Command**: `todo update <id> --title <title> --description <description>`
- **Parameters**:
  - `id` (required): Task ID (integer)
  - `--title` (optional): New task title (string)
  - `--description` (optional): New task description (string)
- **Output**: Task updated successfully
- **Error cases**: Task ID doesn't exist, both title and description are None

### Delete Task
- **Command**: `todo delete <id>`
- **Parameters**:
  - `id` (required): Task ID (integer)
- **Output**: Task deleted successfully
- **Error cases**: Task ID doesn't exist

### Mark Complete
- **Command**: `todo complete <id>`
- **Parameters**:
  - `id` (required): Task ID (integer)
- **Output**: Task marked as complete
- **Error cases**: Task ID doesn't exist

### Mark Incomplete
- **Command**: `todo incomplete <id>`
- **Parameters**:
  - `id` (required): Task ID (integer)
- **Output**: Task marked as incomplete
- **Error cases**: Task ID doesn't exist