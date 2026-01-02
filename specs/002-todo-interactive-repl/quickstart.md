# Quickstart Guide: Todo App Interactive REPL

## Installation

This is a Python-only application with no external dependencies. Simply ensure you have Python 3.13+ installed.

## Usage

### Interactive Mode (Primary Interface)

To start the interactive mode, run the application without any subcommands:

```bash
python -m src.main
```

This will present you with the interactive REPL:
```
Welcome to the Todo Python Console App!
Type 'help' for available commands or 'exit' to quit.

> 
```

#### Available Interactive Commands:

- **add <title> [description]** - Add a new task
  Example: `add Buy groceries from the market`

- **list** - List all tasks with formatted table
  Example: `list`

- **update <id> [title] [description]** - Update task title and/or description
  Example: `update 1 New title for task`
  Example: `update 1 "New title" "New description"`

- **delete <id>** - Delete task by ID
  Example: `delete 1`

- **complete <id>** - Mark task as complete
  Example: `complete 1`

- **incomplete <id>** - Mark task as incomplete
  Example: `incomplete 1`

- **help** - Show this help message
  Example: `help`

- **exit** - Exit the application
  Example: `exit`

### CLI Subcommands (Fallback Interface)

The application maintains backward compatibility with CLI subcommands when arguments are provided:

#### Adding a task
```bash
python -m src.main add --title "Buy groceries" --description "Milk, bread, eggs"
```

#### Listing all tasks
```bash
python -m src.main list
```

#### Updating a task
```bash
python -m src.main update 1 --title "Buy food" --description "Milk, bread, eggs, fruit"
```

#### Deleting a task
```bash
python -m src.main delete 1
```

#### Marking a task as complete
```bash
python -m src.main complete 1
```

#### Marking a task as incomplete
```bash
python -m src.main incomplete 1
```

## Project Structure

```
src/
├── __init__.py
├── main.py              # Main entry point with interactive/CLI logic
├── todo.py              # Task dataclass and TodoList class
└── cli.py               # CLI handler and interactive mode implementation
```

## Key Classes

- `Task`: Dataclass representing a single todo item
- `TodoList`: Class managing the collection of tasks
- `CLIHandler`: Class handling both argparse commands and interactive mode