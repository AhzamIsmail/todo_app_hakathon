# API Contracts: Todo App Interactive REPL

## CLI Commands

### Add Task (Interactive)
- **Command**: `add <title> [description]`
- **Parameters**:
  - `title` (required): Task title (string)
  - `description` (optional): Task description (string)
- **Output**: Task added successfully with auto-generated ID
- **Error cases**: Title is empty or None

### Add Task (CLI Subcommand)
- **Command**: `todo add --title <title> --description <description>`
- **Parameters**:
  - `--title` (required): Task title (string)
  - `--description` (optional): Task description (string)
- **Output**: Task added successfully with auto-generated ID
- **Error cases**: Title is empty or None

### List Tasks (Interactive)
- **Command**: `list`
- **Parameters**: None
- **Output**: Formatted table of all tasks with ID, status, title, and description
- **Error cases**: None (shows empty list if no tasks)

### List Tasks (CLI Subcommand)
- **Command**: `todo list`
- **Parameters**: None
- **Output**: Formatted table of all tasks with ID, status, title, and description
- **Error cases**: None (shows empty list if no tasks)

### Update Task (Interactive)
- **Command**: `update <id> [title] [description]`
- **Parameters**:
  - `id` (required): Task ID (integer)
  - `title` (optional): New task title (string)
  - `description` (optional): New task description (string)
- **Output**: Task updated successfully
- **Error cases**: Task ID doesn't exist, both title and description are None

### Update Task (CLI Subcommand)
- **Command**: `todo update <id> --title <title> --description <description>`
- **Parameters**:
  - `id` (required): Task ID (integer)
  - `--title` (optional): New task title (string)
  - `--description` (optional): New task description (string)
- **Output**: Task updated successfully
- **Error cases**: Task ID doesn't exist, both title and description are None

### Delete Task (Interactive)
- **Command**: `delete <id>`
- **Parameters**:
  - `id` (required): Task ID (integer)
- **Output**: Task deleted successfully
- **Error cases**: Task ID doesn't exist

### Delete Task (CLI Subcommand)
- **Command**: `todo delete <id>`
- **Parameters**:
  - `id` (required): Task ID (integer)
- **Output**: Task deleted successfully
- **Error cases**: Task ID doesn't exist

### Mark Complete (Interactive)
- **Command**: `complete <id>`
- **Parameters**:
  - `id` (required): Task ID (integer)
- **Output**: Task marked as complete
- **Error cases**: Task ID doesn't exist

### Mark Complete (CLI Subcommand)
- **Command**: `todo complete <id>`
- **Parameters**:
  - `id` (required): Task ID (integer)
- **Output**: Task marked as complete
- **Error cases**: Task ID doesn't exist

### Mark Incomplete (Interactive)
- **Command**: `incomplete <id>`
- **Parameters**:
  - `id` (required): Task ID (integer)
- **Output**: Task marked as incomplete
- **Error cases**: Task ID doesn't exist

### Mark Incomplete (CLI Subcommand)
- **Command**: `todo incomplete <id>`
- **Parameters**:
  - `id` (required): Task ID (integer)
- **Output**: Task marked as incomplete
- **Error cases**: Task ID doesn't exist

### Help (Interactive)
- **Command**: `help`
- **Parameters**: None
- **Output**: List of all available commands with descriptions
- **Error cases**: None

### Exit (Interactive)
- **Command**: `exit`
- **Parameters**: None
- **Output**: "Goodbye!" message and application termination
- **Error cases**: None