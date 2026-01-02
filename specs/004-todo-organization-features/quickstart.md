# Quickstart: Todo Organization & Usability Features

## Overview
This guide helps you get started with the enhanced Todo console app featuring organization and usability improvements including priorities, tags, search, filter, and sort capabilities.

## Prerequisites
- Python 3.13+ installed on your system

## Running the Application

### Interactive Mode (Default)
```bash
python -m src.main
```

This starts the interactive REPL with the following welcome message:
```
Welcome to the Todo Python Console App!
Type 'help' for available commands or 'exit' to quit.
>
```

### CLI Commands
You can also use CLI subcommands:
```bash
python -m src.main add --title "Buy groceries" --description "Milk, bread, eggs"
python -m src.main list
python -m src.main complete 1
```

## New Features

### 1. Setting Task Priorities
```bash
# Set a task's priority
> priority 1 high
Set task 1 priority to high

# Tasks display priority indicators: [○] [H] 1: Task title
```

### 2. Adding Tags to Tasks
```bash
# Add tags to a task
> tag 1 add work urgent
Added tags 'work', 'urgent' to task 1

# Tasks display tags: [○] [H] [work urgent] 1: Task title
```

### 3. Searching Tasks
```bash
# Search tasks by keyword
> search meeting
[○] [H] [work] 1: Schedule team meeting
[✓] [M] [personal] 3: Meeting with advisor
```

### 4. Filtering Tasks
```bash
# Filter by status
> filter status active
[○] [H] [work] 1: Schedule team meeting

# Filter by priority
> filter priority high
[○] [H] [work] 1: Schedule team meeting

# Filter by tag
> filter tag work
[○] [H] [work] 1: Schedule team meeting
```

### 5. Sorting Tasks
```bash
# Sort by priority
> sort priority
[○] [H] [work] 1: Schedule team meeting
[✓] [M] [personal] 3: Meeting with advisor
[○] [L] [home] 2: Buy groceries

# Sort alphabetically
> sort alpha
[○] [L] [home] 2: Buy groceries
[✓] [M] [personal] 3: Meeting with advisor
[○] [H] [work] 1: Schedule team meeting
```

### 6. Enhanced List Command
```bash
# Use flags with list command
> list --search meeting
> list --filter priority high
> list --sort alpha
```

## Project Structure
```
src/
├── __init__.py
├── todo.py              # Task data model and TodoList business logic
├── cli.py               # CLI handler and interactive mode
└── main.py              # Main entry point
```

## Key Classes
- `Task`: Enhanced with priority and tags fields
- `TodoList`: Extended with search, filter, sort methods
- `CLIHandler`: Handles both CLI and interactive commands
- `Priority`: Enum for task priority levels (HIGH, MEDIUM, LOW)