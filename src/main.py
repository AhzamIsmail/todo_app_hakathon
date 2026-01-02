"""
Todo App - Main Entry Point

This is the main entry point for the Todo application.
It handles command line arguments and starts either the CLI mode or interactive mode.
"""
import sys
from pathlib import Path
from datetime import datetime
# Add the src directory to the path to allow imports
sys.path.append(str(Path(__file__).parent))

from todo import TodoList, Priority
from cli import CLIHandler


def run_interactive(todo_list: TodoList) -> None:
    """
    Run the interactive REPL mode for the Todo application.

    Args:
        todo_list: The TodoList instance to operate on
    """
    print("Welcome to the Todo Python Console App!")

    # Check for reminders on startup
    reminders = todo_list.check_reminders()
    if reminders:
        print("\n=== REMINDERS ===")
        for task in reminders:
            if todo_list.is_overdue(task):
                print(f"Task {task.id} \"{task.title}\" is OVERDUE (was due {task.due_date.strftime('%Y-%m-%d %H:%M') if task.due_date else 'N/A'})")
            elif todo_list.is_due_today(task):
                time_str = task.due_date.strftime('%H:%M') if task.due_date else 'N/A'
                print(f"Task {task.id} \"{task.title}\" is due today at {time_str}")
        print("=================")

    print("Type 'help' for available commands or 'exit' to quit.")

    while True:
        try:
            command_input = input("> ")
            command_parts = command_input.strip().split()

            if not command_parts:
                continue

            command = command_parts[0].lower()

            if command == "help":
                print_help()
            elif command == "exit":
                print("Goodbye!")
                break
            elif command == "list":
                list_tasks(todo_list)
            elif command == "add":
                handle_add_command(todo_list, command_parts)
            elif command == "delete":
                handle_delete_command(todo_list, command_parts)
            elif command == "update":
                handle_update_command(todo_list, command_parts)
            elif command == "complete":
                handle_complete_command(todo_list, command_parts)
            elif command == "priority":
                handle_priority_command(todo_list, command_parts)
            elif command == "tag":
                handle_tag_command(todo_list, command_parts)
            elif command == "search":
                handle_search_command(todo_list, command_parts)
            elif command == "filter":
                handle_filter_command(todo_list, command_parts)
            elif command == "sort":
                handle_sort_command(todo_list, command_parts)
            elif command == "due":
                handle_due_command(todo_list, command_parts)
            elif command == "recurring":
                handle_recurring_command(todo_list, command_parts)
            elif command == "reminders":
                handle_reminders_command(todo_list, command_parts)
            else:
                print("Unknown command. Type 'help' for available commands.")

            # After most commands, show the updated task list (except for help and exit)
            if command not in ["help", "exit", "search", "filter", "sort", "reminders"]:
                list_tasks(todo_list)

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except EOFError:
            print("\nGoodbye!")
            break


def print_help():
    """Print the help message with available commands."""
    help_text = """Available commands:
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
  exit                          - Exit the application"""
    print(help_text)


def list_tasks(todo_list: TodoList, tasks_to_list=None):
    """List tasks in the todo list."""
    if tasks_to_list is None:
        tasks = todo_list.list_tasks()
    else:
        tasks = tasks_to_list

    if not tasks:
        print("No tasks yet. Add one with 'add'!")
    else:
        # Print header row
        print(f"{'ID':<4} {'Prio':<4} {'Tags':<15} {'Title':<20} {'Description':<20} {'Due Date':<17} {'Status'}")
        print("-" * 90)

        for task in tasks:
            status = "x" if task.completed else " "
            priority_indicator = f"[{task.priority.value[0].upper()}]"  # [H], [M], or [L]
            tags_str = f"[{', '.join(task.tags)}]" if task.tags else "[---]"
            description = task.description if task.description else ""

            # Format due date
            if task.due_date:
                due_date_str = task.due_date.strftime('%Y-%m-%d %H:%M')
            else:
                due_date_str = "---"

            # Add overdue indicator if needed
            title_prefix = ""
            if not task.completed and task.due_date and todo_list.is_overdue(task):
                title_prefix = "**[OVERDUE]** "

            # Add recurring indicator if needed
            recurring_indicator = " [R]" if task.recurrence else ""

            # Format the output in the required order: ID | PRIORITY | TAGS | TITLE | DESCRIPTION | DUE DATE | STATUS
            print(f"{task.id:<4} {priority_indicator:<4} {tags_str:<15} {title_prefix}{task.title}{recurring_indicator:<20} {description:<20} {due_date_str:<17} [{status}]")


def handle_add_command(todo_list: TodoList, command_parts):
    """Handle the add command."""
    if len(command_parts) < 2:
        print("Usage: add <title> [description]")
        return

    title = command_parts[1]
    description = " ".join(command_parts[2:]) if len(command_parts) > 2 else ""
    task_id = todo_list.add_task(title, description)
    print(f"Added task {task_id}: {title}")


def handle_delete_command(todo_list: TodoList, command_parts):
    """Handle the delete command."""
    if len(command_parts) != 2:
        print("Usage: delete <id>")
        return

    try:
        task_id = int(command_parts[1])
        if todo_list.delete_task(task_id):
            print(f"Deleted task {task_id}")
        else:
            print(f"Task {task_id} not found")
    except ValueError:
        print("Task ID must be a number")


def handle_update_command(todo_list: TodoList, command_parts):
    """Handle the update command."""
    if len(command_parts) < 3:
        print("Usage: update <id> [title] [description]")
        return

    try:
        task_id = int(command_parts[1])
        title = command_parts[2] if len(command_parts) > 2 else None
        description = " ".join(command_parts[3:]) if len(command_parts) > 3 else None

        # If only ID is provided, don't update anything
        if title is None and description is None:
            print("Usage: update <id> [title] [description]")
            return

        if todo_list.update_task(task_id, title, description):
            print(f"Updated task {task_id}")
        else:
            print(f"Task {task_id} not found")
    except ValueError:
        print("Task ID must be a number")


def handle_complete_command(todo_list: TodoList, command_parts):
    """Handle the complete command."""
    if len(command_parts) != 2:
        print("Usage: complete <id>")
        return

    try:
        task_id = int(command_parts[1])
        if todo_list.complete_task(task_id):
            task = next((t for t in todo_list.list_tasks() if t.id == task_id), None)
            if task:
                status = "completed" if task.completed else "incomplete"
                print(f"Marked task {task_id} as {status}")

                # Check if the completed task was recurring and created a new instance
                # Find the new task that was created (should have the same title and be the latest)
                new_task = None
                for t in todo_list.list_tasks():
                    if (t.title == task.title and
                        t.id != task.id and
                        t.completed == False and
                        t.recurrence == task.recurrence and
                        t.id == todo_list.next_id - 1):  # The most recently created task
                        new_task = t
                        break

                if new_task:
                    print(f"Added task {new_task.id}: {new_task.title} (new instance from recurring task)")
        else:
            print(f"Task {task_id} not found")
    except ValueError:
        print("Task ID must be a number")


def handle_priority_command(todo_list: TodoList, command_parts):
    """Handle the priority command."""
    if len(command_parts) != 3:
        print("Usage: priority <id> <high|medium|low>")
        return

    try:
        task_id = int(command_parts[1])
        priority_str = command_parts[2].lower()

        if priority_str == "high":
            priority = Priority.HIGH
        elif priority_str == "medium":
            priority = Priority.MEDIUM
        elif priority_str == "low":
            priority = Priority.LOW
        else:
            print("Priority must be one of: high, medium, low")
            return

        if todo_list.set_task_priority(task_id, priority):
            print(f"Set task {task_id} priority to {priority_str}")
        else:
            print(f"Task {task_id} not found")
    except ValueError:
        print("Task ID must be a number")


def handle_tag_command(todo_list: TodoList, command_parts):
    """Handle the tag command."""
    if len(command_parts) < 3:
        print("Usage: tag <id> add <tag1> [tag2...] OR tag <id> remove <tag>")
        return

    try:
        task_id = int(command_parts[1])
        action = command_parts[2].lower()

        if action == "add" and len(command_parts) >= 4:
            tags = command_parts[3:]
            success_count = 0
            for tag in tags:
                if todo_list.add_task_tag(task_id, tag):
                    success_count += 1
            if success_count > 0:
                print(f"Added {success_count} tag(s) to task {task_id}")
            else:
                print(f"Task {task_id} not found")
        elif action == "remove" and len(command_parts) == 4:
            tag = command_parts[3]
            if todo_list.remove_task_tag(task_id, tag):
                print(f"Removed tag '{tag}' from task {task_id}")
            else:
                print(f"Task {task_id} not found or tag '{tag}' not on task")
        else:
            print("Usage: tag <id> add <tag1> [tag2...] OR tag <id> remove <tag>")
    except ValueError:
        print("Task ID must be a number")


def handle_search_command(todo_list: TodoList, command_parts):
    """Handle the search command."""
    if len(command_parts) != 2:
        print("Usage: search <keyword>")
        return

    keyword = command_parts[1]
    matching_tasks = todo_list.search_tasks(keyword)
    print(f"Search results for '{keyword}':")
    list_tasks(todo_list, matching_tasks)


def handle_filter_command(todo_list: TodoList, command_parts):
    """Handle the filter command."""
    if len(command_parts) < 3:
        print("Usage: filter status <active|completed> OR filter priority <high|medium|low> OR filter tag <tag>")
        return

    filter_type = command_parts[1].lower()
    filter_value = command_parts[2].lower()

    if filter_type == "status" and filter_value in ["active", "completed"]:
        filtered_tasks = todo_list.filter_tasks(filter_type, filter_value)
        print(f"Filtered by status '{filter_value}':")
        list_tasks(todo_list, filtered_tasks)
    elif filter_type == "priority" and filter_value in ["high", "medium", "low"]:
        filtered_tasks = todo_list.filter_tasks(filter_type, filter_value)
        print(f"Filtered by priority '{filter_value}':")
        list_tasks(todo_list, filtered_tasks)
    elif filter_type == "tag":
        filtered_tasks = todo_list.filter_tasks(filter_type, filter_value)
        print(f"Filtered by tag '{filter_value}':")
        list_tasks(todo_list, filtered_tasks)
    else:
        print("Invalid filter parameters. Use: filter status <active|completed> OR filter priority <high|medium|low> OR filter tag <tag>")


def handle_sort_command(todo_list: TodoList, command_parts):
    """Handle the sort command."""
    if len(command_parts) != 2:
        print("Usage: sort priority OR sort alpha")
        return

    sort_type = command_parts[1].lower()

    if sort_type in ["priority", "alpha"]:
        sorted_tasks = todo_list.sort_tasks(sort_type)
        print(f"Sorted by {sort_type}:")
        list_tasks(todo_list, sorted_tasks)
    else:
        print("Invalid sort type. Use: sort priority OR sort alpha")


def handle_due_command(todo_list: TodoList, command_parts):
    """Handle the due command."""
    if len(command_parts) < 3:
        print("Usage: due <id> <date> [time]")
        print("Date formats: YYYY-MM-DD, natural language (tomorrow, next friday, etc.)")
        return

    try:
        task_id = int(command_parts[1])
        date_str = " ".join(command_parts[2:])  # Join date and optional time

        if todo_list.set_due_date(task_id, date_str):
            print(f"Set due date for task {task_id}")
        else:
            print(f"Task {task_id} not found or invalid date format. Use YYYY-MM-DD [HH:MM] or natural language like 'tomorrow'")
    except ValueError:
        print("Task ID must be a number")


def handle_recurring_command(todo_list: TodoList, command_parts):
    """Handle the recurring command."""
    if len(command_parts) != 3:
        print("Usage: recurring <id> <pattern>")
        print("Patterns: daily, weekly, monthly, yearly, off")
        return

    try:
        task_id = int(command_parts[1])
        pattern = command_parts[2].lower()

        if todo_list.set_recurring(task_id, pattern):
            if pattern == 'off':
                print(f"Turned off recurrence for task {task_id}")
            else:
                print(f"Set recurrence for task {task_id} to {pattern}")
        else:
            print(f"Task {task_id} not found or invalid recurrence pattern. Use: daily, weekly, monthly, yearly, or off")
    except ValueError:
        print("Task ID must be a number")


def handle_reminders_command(todo_list: TodoList, command_parts):
    """Handle the reminders command."""
    if len(command_parts) != 1:  # No additional arguments expected
        print("Usage: reminders")
        return

    reminders = todo_list.check_reminders()
    if reminders:
        print("=== CURRENT REMINDERS ===")
        for task in reminders:
            if todo_list.is_overdue(task):
                print(f"Task {task.id} \"{task.title}\" is OVERDUE (was due {task.due_date.strftime('%Y-%m-%d %H:%M') if task.due_date else 'N/A'})")
            elif todo_list.is_due_today(task):
                time_str = task.due_date.strftime('%H:%M') if task.due_date else 'N/A'
                print(f"Task {task.id} \"{task.title}\" is due today at {time_str}")
        print("=======================")
    else:
        print("No reminders at this time.")


def main():
    """
    Main function to run the Todo application.

    Initializes the TodoList and CLIHandler, then processes
    command line arguments or starts interactive mode.
    """
    # Initialize the todo list and CLI handler
    todo_list = TodoList()
    cli_handler = CLIHandler(todo_list)

    # If no arguments provided, run in interactive mode
    if len(sys.argv) == 1:
        run_interactive(todo_list)
    else:
        # Keep existing argparse behavior (if any)
        print("Todo App initialized with arguments")


if __name__ == "__main__":
    main()