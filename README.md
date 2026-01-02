# Todo App with Organization & Usability Features

This is an enhanced command-line Todo application that allows users to manage tasks with additional organization and usability features.

## Features

- Add, list, update, delete, and complete tasks
- Assign priority levels (high, medium, low) to tasks
- Add tags to tasks for categorization
- Search tasks by keyword
- Filter tasks by status, priority, or tag
- Sort tasks by priority or alphabetically
- Interactive REPL mode for easy task management

## Usage

### Interactive Mode (Default)

Run the application without arguments to start the interactive mode:

```bash
python -m src.main
```

This starts the interactive REPL with commands like:

```
Welcome to the Todo Python Console App!
Type 'help' for available commands or 'exit' to quit.
> 
```

### Available Commands

- `add <title> [description]` - Add a new task
- `delete <id>` - Delete a task by ID
- `update <id> [title] [desc]` - Update a task's title and/or description
- `list` - List all tasks
- `complete <id>` - Mark a task as complete/incomplete
- `priority <id> <high|medium|low>` - Set task priority
- `tag <id> add <tag1> [tag2...]` - Add tags to a task
- `tag <id> remove <tag>` - Remove a tag from a task
- `search <keyword>` - Search tasks by keyword
- `filter status <active|completed>` - Filter by status
- `filter priority <high|medium|low>` - Filter by priority
- `filter tag <tag>` - Filter by tag
- `sort priority` - Sort by priority
- `sort alpha` - Sort alphabetically
- `help` - Show this help message
- `exit` - Exit the application

### Examples

#### Adding a task with priority and tags:
```
> add Complete project proposal Write a detailed proposal for the new project
Added task 1: Complete project proposal
[○] [M] 1: Complete project proposal
      Write a detailed proposal for the new project

> priority 1 high
Set task 1 priority to high
[○] [H] 1: Complete project proposal
      Write a detailed proposal for the new project

> tag 1 add work urgent
Added 2 tag(s) to task 1
[○] [H] [work, urgent] 1: Complete project proposal
      Write a detailed proposal for the new project
```

#### Searching for tasks:
```
> search project
Search results for 'project':
[○] [H] [work, urgent] 1: Complete project proposal
      Write a detailed proposal for the new project
```

#### Filtering tasks:
```
> filter priority high
Filtered by priority 'high':
[○] [H] [work, urgent] 1: Complete project proposal
      Write a detailed proposal for the new project
```

#### Sorting tasks:
```
> sort priority
Sorted by priority:
[○] [H] [work, urgent] 1: Complete project proposal
      Write a detailed proposal for the new project
```

## Project Structure

```
src/
├── __init__.py
├── todo.py              # Task data model and TodoList business logic
├── cli.py               # CLI handler and interactive mode
└── main.py              # Main entry point
```

## Requirements

- Python 3.13+
- Standard library only (no external dependencies)