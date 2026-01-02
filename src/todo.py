"""
Todo App - Data models and business logic

This module contains the data models (Task) and business logic (TodoList)
for the todo application.
"""
from dataclasses import dataclass
from typing import List, Optional
from enum import Enum
from datetime import datetime, timedelta
import re


class Priority(Enum):
    """
    Enum representing the priority levels for tasks.
    """
    LOW = "low"
    MEDIUM = "medium"  # Default
    HIGH = "high"


@dataclass
class Task:
    """
    Represents a single todo item.

    Attributes:
        id: Unique identifier for the task
        title: Task title
        description: Task description
        completed: Completion status
        priority: Priority level (HIGH, MEDIUM, LOW)
        tags: List of tags associated with the task
        due_date: Optional due date/time for the task
        recurrence: Optional recurrence pattern (daily, weekly, monthly, yearly)
    """
    id: int
    title: str
    description: str = ""
    completed: bool = False
    priority: Priority = Priority.MEDIUM  # Default to medium
    tags: List[str] = None  # List of tags, default to empty list
    due_date: Optional[datetime] = None  # Optional due date/time
    recurrence: Optional[str] = None  # Recurrence pattern: daily, weekly, monthly, yearly

    def __post_init__(self):
        if self.tags is None:
            self.tags = []


class TodoList:
    """
    Manages a collection of Task objects.

    This class handles all operations related to tasks including
    adding, updating, deleting, and marking tasks as complete.
    """

    def __init__(self):
        """
        Initialize an empty TodoList with starting ID of 1.
        """
        self.tasks: List[Task] = []
        self.next_id: int = 1

    def add_task(self, title: str, description: str = "", priority: Priority = Priority.MEDIUM, tags: List[str] = None) -> int:
        """
        Add a new task to the todo list.

        Args:
            title: The title of the task
            description: The description of the task (optional)
            priority: The priority level of the task (optional, defaults to MEDIUM)
            tags: List of tags for the task (optional)

        Returns:
            The ID of the newly created task
        """
        if tags is None:
            tags = []

        task = Task(
            id=self.next_id,
            title=title,
            description=description,
            completed=False,
            priority=priority,
            tags=tags
        )
        self.tasks.append(task)
        task_id = self.next_id
        self.next_id += 1
        return task_id

    def list_tasks(self) -> List[Task]:
        """
        Get a list of all tasks.

        Returns:
            A list of all Task objects
        """
        return self.tasks

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """
        Update a task's title and/or description.

        Args:
            task_id: The ID of the task to update
            title: New title (optional)
            description: New description (optional)

        Returns:
            True if the task was found and updated, False otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                if title is not None:
                    task.title = title
                if description is not None:
                    task.description = description
                return True
        return False

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if the task was found and deleted, False otherwise
        """
        for i, task in enumerate(self.tasks):
            if task.id == task_id:
                del self.tasks[i]
                return True
        return False

    def complete_task(self, task_id: int, completed: bool = True) -> bool:
        """
        Mark a task as complete or incomplete.

        Args:
            task_id: The ID of the task to update
            completed: Whether the task should be marked as completed (default True)

        Returns:
            True if the task was found and updated, False otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                task.completed = completed

                # Handle recurring tasks
                if completed and task.recurrence:
                    # Calculate next occurrence date
                    next_date = self.calculate_next_date(task.due_date, task.recurrence)
                    if next_date:
                        # Create a new task with the same properties but updated due date
                        new_task = Task(
                            id=self.next_id,
                            title=task.title,
                            description=task.description,
                            completed=False,  # New task is not completed
                            priority=task.priority,
                            tags=task.tags.copy(),  # Copy the tags
                            due_date=next_date,  # Set the next occurrence date
                            recurrence=task.recurrence  # Keep the recurrence pattern
                        )
                        self.tasks.append(new_task)
                        self.next_id += 1

                return True
        return False

    def set_task_priority(self, task_id: int, priority: Priority) -> bool:
        """
        Set the priority of a task by ID.

        Args:
            task_id: The ID of the task to update
            priority: The new priority level

        Returns:
            True if the task was found and updated, False otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                task.priority = priority
                return True
        return False

    def add_task_tag(self, task_id: int, tag: str) -> bool:
        """
        Add a tag to a task by ID.

        Args:
            task_id: The ID of the task to update
            tag: The tag to add

        Returns:
            True if the task was found and tag was added, False otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                if tag not in task.tags:
                    task.tags.append(tag)
                return True
        return False

    def remove_task_tag(self, task_id: int, tag: str) -> bool:
        """
        Remove a tag from a task by ID.

        Args:
            task_id: The ID of the task to update
            tag: The tag to remove

        Returns:
            True if the task was found and tag was removed, False otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                if tag in task.tags:
                    task.tags.remove(tag)
                    return True
                return False  # Tag not found on this task
        return False  # Task not found

    def search_tasks(self, keyword: str) -> List[Task]:
        """
        Search tasks by keyword in title or description (case-insensitive).

        Args:
            keyword: The keyword to search for

        Returns:
            List of tasks that match the search criteria
        """
        keyword_lower = keyword.lower()
        matching_tasks = []
        for task in self.tasks:
            if (keyword_lower in task.title.lower() or
                keyword_lower in task.description.lower()):
                matching_tasks.append(task)
        return matching_tasks

    def filter_tasks(self, filter_type: str, filter_value) -> List[Task]:
        """
        Filter tasks by specified criteria.

        Args:
            filter_type: The type of filter ('status', 'priority', 'tag')
            filter_value: The value to filter by

        Returns:
            List of tasks that match the filter criteria
        """
        filtered_tasks = []
        for task in self.tasks:
            if filter_type == 'status':
                if (filter_value == 'active' and not task.completed) or \
                   (filter_value == 'completed' and task.completed):
                    filtered_tasks.append(task)
            elif filter_type == 'priority':
                if task.priority.value == filter_value:
                    filtered_tasks.append(task)
            elif filter_type == 'tag':
                if filter_value in task.tags:
                    filtered_tasks.append(task)
        return filtered_tasks

    def sort_tasks(self, sort_type: str, reverse: bool = False) -> List[Task]:
        """
        Sort tasks by specified criteria.

        Args:
            sort_type: The type of sort ('priority', 'alpha', 'id')
            reverse: Whether to reverse the sort order (default False)

        Returns:
            List of tasks sorted according to the specified criteria
        """
        if sort_type == 'priority':
            # Sort by priority: HIGH, MEDIUM, LOW
            priority_order = {Priority.HIGH: 3, Priority.MEDIUM: 2, Priority.LOW: 1}
            return sorted(self.tasks, key=lambda t: priority_order[t.priority], reverse=reverse)
        elif sort_type == 'alpha':
            # Sort alphabetically by title
            return sorted(self.tasks, key=lambda t: t.title.lower(), reverse=reverse)
        elif sort_type == 'id':
            # Sort by task ID
            return sorted(self.tasks, key=lambda t: t.id, reverse=reverse)
        else:
            # Return unsorted if unknown sort type
            return self.tasks.copy()

    def parse_date_string(self, date_str: str) -> Optional[datetime]:
        """
        Parse a date string in various formats including natural language.

        Args:
            date_str: Date string in format "YYYY-MM-DD [HH:MM]" or natural language

        Returns:
            Parsed datetime object or None if parsing fails
        """
        if not date_str:
            return None

        date_str = date_str.lower().strip()
        today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
        current_time = datetime.now()

        # Handle natural language expressions
        if date_str == "today":
            return today
        elif date_str == "tomorrow":
            return today + timedelta(days=1)
        elif date_str == "yesterday":
            return today - timedelta(days=1)

        # Handle "next <day>" expressions
        day_match = re.match(r"next\s+(\w+)", date_str)
        if day_match:
            target_day = day_match.group(1).capitalize()
            days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
            if target_day in days:
                current_weekday = current_time.weekday()  # Monday is 0, Sunday is 6
                target_weekday = days.index(target_day)
                days_ahead = target_weekday - current_weekday
                if days_ahead <= 0:  # Target day already happened this week
                    days_ahead += 7
                return today + timedelta(days=days_ahead)

        # Handle "in X days/weeks" expressions
        relative_match = re.match(r"in\s+(\d+)\s+(day|days|week|weeks)", date_str)
        if relative_match:
            quantity = int(relative_match.group(1))
            unit = relative_match.group(2)
            if "day" in unit:
                return today + timedelta(days=quantity)
            elif "week" in unit:
                return today + timedelta(weeks=quantity)

        # Try to parse strict format like "YYYY-MM-DD" or "YYYY-MM-DD HH:MM"
        try:
            if " " in date_str or "-" in date_str:
                # Handle "YYYY-MM-DD HH:MM" or "YYYY-MM-DD"
                formats = ["%Y-%m-%d", "%Y-%m-%d %H:%M", "%Y-%m-%d %H:%M:%S"]
                for fmt in formats:
                    try:
                        return datetime.strptime(date_str, fmt)
                    except ValueError:
                        continue
        except ValueError:
            pass

        # If no format matches, return None
        return None

    def calculate_next_date(self, current_due: Optional[datetime], rule: str) -> Optional[datetime]:
        """
        Calculate the next occurrence date based on the recurrence rule.

        Args:
            current_due: The current due date
            rule: The recurrence rule (daily, weekly, monthly, yearly)

        Returns:
            The next occurrence date or None if invalid rule
        """
        if not current_due:
            return None

        if rule == "daily":
            return current_due + timedelta(days=1)
        elif rule == "weekly":
            return current_due + timedelta(weeks=1)
        elif rule == "monthly":
            # Calculate next month by adding 1 to the month
            if current_due.month == 12:
                next_date = current_due.replace(year=current_due.year + 1, month=1)
            else:
                try:
                    next_date = current_due.replace(month=current_due.month + 1)
                except ValueError:
                    # Handle case where day doesn't exist in next month (e.g., Jan 31 -> Feb 31)
                    # Move to last day of next month
                    next_month = current_due.month + 1
                    next_year = current_due.year

                    # Get the last day of the next month
                    if next_month in [1, 3, 5, 7, 8, 10, 12]:
                        last_day = 31
                    elif next_month in [4, 6, 9, 11]:
                        last_day = 30
                    else:  # February
                        if next_year % 4 == 0 and (next_year % 100 != 0 or next_year % 400 == 0):
                            last_day = 29  # Leap year
                        else:
                            last_day = 28

                    next_date = current_due.replace(year=next_year, month=next_month, day=last_day)

            return next_date
        elif rule == "yearly":
            try:
                # Try to add one year
                next_date = current_due.replace(year=current_due.year + 1)
            except ValueError:
                # Handle leap year case (Feb 29 -> Feb 28 in non-leap year)
                next_date = current_due.replace(year=current_due.year + 1, day=28)

            return next_date
        else:
            return None

    def is_overdue(self, task: Task) -> bool:
        """
        Check if a task is overdue.

        Args:
            task: The task to check

        Returns:
            True if the task is overdue, False otherwise
        """
        if not task.due_date or task.completed:
            return False
        return task.due_date < datetime.now()

    def is_due_today(self, task: Task) -> bool:
        """
        Check if a task is due today.

        Args:
            task: The task to check

        Returns:
            True if the task is due today, False otherwise
        """
        if not task.due_date or task.completed:
            return False

        today_start = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
        today_end = today_start + timedelta(days=1) - timedelta(microseconds=1)

        return today_start <= task.due_date <= today_end

    def set_due_date(self, task_id: int, date_str: str) -> bool:
        """
        Set the due date for a task by ID.

        Args:
            task_id: The ID of the task to update
            date_str: Date string in format "YYYY-MM-DD [HH:MM]" or natural language

        Returns:
            True if the task was found and due date was set, False otherwise
        """
        task = None
        for t in self.tasks:
            if t.id == task_id:
                task = t
                break

        if task is None:
            return False

        # Parse the date string
        parsed_date = self.parse_date_string(date_str)
        if parsed_date is None:
            return False

        # Set the due date
        task.due_date = parsed_date
        return True

    def set_recurring(self, task_id: int, rule: str) -> bool:
        """
        Set the recurrence pattern for a task by ID.

        Args:
            task_id: The ID of the task to update
            rule: The recurrence rule (daily, weekly, monthly, yearly, or 'off')

        Returns:
            True if the task was found and recurrence was set, False otherwise
        """
        task = None
        for t in self.tasks:
            if t.id == task_id:
                task = t
                break

        if task is None:
            return False

        # Validate the recurrence rule
        valid_rules = ['daily', 'weekly', 'monthly', 'yearly', 'off']
        if rule not in valid_rules:
            return False

        # Set the recurrence rule ('off' means no recurrence)
        if rule == 'off':
            task.recurrence = None
        else:
            task.recurrence = rule

        return True

    def check_reminders(self) -> List[Task]:
        """
        Check for tasks that are overdue or due today.

        Returns:
            List of tasks that are overdue or due today
        """
        reminders = []
        for task in self.tasks:
            if not task.completed and task.due_date:
                if self.is_overdue(task) or self.is_due_today(task):
                    reminders.append(task)
        return reminders