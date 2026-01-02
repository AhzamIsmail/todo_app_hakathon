#!/usr/bin/env python3
"""
Demo script showing all new features for judges
"""

import sys
import os
from pathlib import Path

# Add the src directory to the path to allow imports
sys.path.append(str(Path(__file__).parent / "src"))

from todo import TodoList, Priority


def demo_new_features():
    print("=== Demo: Todo Organization & Usability Features ===\n")
    
    # Initialize the todo list
    todo_list = TodoList()
    
    print("1. Adding tasks with priorities and tags:")
    task1_id = todo_list.add_task("Complete project proposal", "Write a detailed proposal for the new project", Priority.HIGH, ["work", "urgent"])
    print(f"   Added task {task1_id} with HIGH priority and 'work', 'urgent' tags")
    
    task2_id = todo_list.add_task("Buy groceries", "Milk, bread, eggs, fruits", Priority.MEDIUM, ["home"])
    print(f"   Added task {task2_id} with MEDIUM priority and 'home' tag")
    
    task3_id = todo_list.add_task("Schedule team meeting", "Coordinate with team members for project kickoff", Priority.LOW, ["work", "meeting"])
    print(f"   Added task {task3_id} with LOW priority and 'work', 'meeting' tags")
    
    print("\n2. Displaying tasks with priority indicators [H/M/L] and tags:")
    for task in todo_list.list_tasks():
        status = "X" if task.completed else "O"
        priority_indicator = task.priority.value[0].upper()  # H, M, or L
        tags_str = f" [{', '.join(task.tags)}]" if task.tags else ""
        print(f"   [{status}] [{priority_indicator}]{tags_str} {task.id}: {task.title}")
    
    print("\n3. Updating task priority:")
    todo_list.set_task_priority(task2_id, Priority.HIGH)
    print(f"   Updated task {task2_id} priority to HIGH")
    
    print("\n4. Adding more tags to a task:")
    todo_list.add_task_tag(task1_id, "important")
    print(f"   Added 'important' tag to task {task1_id}")
    
    print("\n5. Searching tasks by keyword:")
    search_results = todo_list.search_tasks("project")
    print(f"   Found {len(search_results)} tasks containing 'project':")
    for task in search_results:
        print(f"     - Task {task.id}: {task.title}")
    
    print("\n6. Filtering tasks by priority:")
    high_priority_tasks = todo_list.filter_tasks('priority', 'high')
    print(f"   Found {len(high_priority_tasks)} HIGH priority tasks:")
    for task in high_priority_tasks:
        print(f"     - Task {task.id}: {task.title}")
    
    print("\n7. Filtering tasks by tag:")
    work_tasks = todo_list.filter_tasks('tag', 'work')
    print(f"   Found {len(work_tasks)} tasks with 'work' tag:")
    for task in work_tasks:
        print(f"     - Task {task.id}: {task.title}")
    
    print("\n8. Sorting tasks by priority:")
    sorted_tasks = todo_list.sort_tasks('priority', reverse=True)  # High to low
    print("   Tasks sorted by priority (High to Low):")
    for task in sorted_tasks:
        priority_indicator = task.priority.value[0].upper()
        status = "X" if task.completed else "O"
        print(f"     [{status}] [{priority_indicator}] Task {task.id}: {task.title}")
    
    print("\n9. Sorting tasks alphabetically:")
    alpha_sorted_tasks = todo_list.sort_tasks('alpha')
    print("   Tasks sorted alphabetically:")
    for task in alpha_sorted_tasks:
        print(f"     Task {task.id}: {task.title}")
    
    print("\n10. Filtering tasks by status:")
    active_tasks = todo_list.filter_tasks('status', 'active')
    print(f"   Found {len(active_tasks)} active tasks:")
    for task in active_tasks:
        print(f"     - Task {task.id}: {task.title}")
    
    # Mark a task as complete to demonstrate status filtering
    todo_list.complete_task(task1_id)
    completed_tasks = todo_list.filter_tasks('status', 'completed')
    print(f"   After completing task {task1_id}, found {len(completed_tasks)} completed tasks:")
    for task in completed_tasks:
        print(f"     - Task {task.id}: {task.title}")
    
    print("\n=== All new organization and usability features demonstrated! ===")


if __name__ == "__main__":
    demo_new_features()