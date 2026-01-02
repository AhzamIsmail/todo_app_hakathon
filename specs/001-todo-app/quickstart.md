# Quickstart Guide: Todo App

## Installation

This is a Python-only application with no external dependencies. Simply ensure you have Python 3.13+ installed.

## Usage

### Command-Line Interface

The application supports both subcommand mode and interactive mode:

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

### Interactive Mode

To start the interactive mode, run the application without any subcommands:

```bash
python -m src.main
```

This will present you with a menu:
```
Todo App
1. Add Task
2. List Tasks
3. Update Task
4. Delete Task
5. Mark Complete
6. Mark Incomplete
7. Exit

Enter your choice:
```

## Project Structure

```
src/
├── __init__.py
├── main.py              # Main entry point
├── todo.py              # Task dataclass and TodoList class
└── cli.py               # CLI handler and interactive mode
```

## Key Classes

- `Task`: Dataclass representing a single todo item
- `TodoList`: Class managing the collection of tasks
- `CLIHandler`: Class handling both argparse commands and interactive mode