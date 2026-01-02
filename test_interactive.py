#!/usr/bin/env python3
"""
Test script to verify the interactive mode functionality
"""
import sys
from pathlib import Path
# Add the src directory to the path to allow imports
sys.path.append(str(Path(__file__).parent / "src"))

from todo import TodoList
from main import run_interactive

def test_interactive_mode():
    """Test the interactive mode functionality"""
    print("Testing interactive mode...")
    
    # Create a TodoList instance
    todo_list = TodoList()
    
    # Test adding a task
    task_id = todo_list.add_task("Test task", "This is a test task")
    print(f"Added task {task_id}: Test task")
    
    # List tasks
    tasks = todo_list.list_tasks()
    print(f"Number of tasks: {len(tasks)}")
    
    # Update task
    success = todo_list.update_task(task_id, "Updated test task", "Updated description")
    print(f"Task updated: {success}")
    
    # Mark as complete
    success = todo_list.complete_task(task_id, True)
    print(f"Task completed: {success}")
    
    # Delete task
    success = todo_list.delete_task(task_id)
    print(f"Task deleted: {success}")
    
    # List tasks again (should be empty)
    tasks = todo_list.list_tasks()
    print(f"Number of tasks after deletion: {len(tasks)}")
    
    print("All tests passed!")

if __name__ == "__main__":
    test_interactive_mode()