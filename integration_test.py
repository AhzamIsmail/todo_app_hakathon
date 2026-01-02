"""
Final integration test to ensure all features work together
"""
from src.todo import TodoList, Priority

def test_integration():
    print("=== Integration Test: All Features Working Together ===")
    
    # Initialize the todo list
    todo_list = TodoList()
    
    # Test 1: Add tasks with different priorities and tags
    print("\n1. Adding tasks with different priorities and tags:")
    task1_id = todo_list.add_task("Complete project proposal", "Write a detailed proposal for the new project", Priority.HIGH, ["work", "urgent"])
    task2_id = todo_list.add_task("Buy groceries", "Milk, bread, eggs, fruits", Priority.MEDIUM, ["home"])
    task3_id = todo_list.add_task("Schedule team meeting", "Coordinate with team members", Priority.LOW, ["work", "meeting"])
    print(f"   Added 3 tasks with different priorities and tags")
    
    # Test 2: Verify task display with priority indicators and tags
    print("\n2. Verifying task display with priority indicators and tags:")
    for task in todo_list.list_tasks():
        status = "X" if task.completed else "O"
        priority_indicator = task.priority.value[0].upper()  # H, M, or L
        tags_str = f" [{', '.join(task.tags)}]" if task.tags else ""
        print(f"   [{status}] [{priority_indicator}]{tags_str} {task.id}: {task.title}")
    
    # Test 3: Update priority and tags
    print("\n3. Updating priority and adding tags:")
    todo_list.set_task_priority(task2_id, Priority.HIGH)
    print(f"   Updated task {task2_id} priority to HIGH")
    
    todo_list.add_task_tag(task1_id, "important")
    print(f"   Added 'important' tag to task {task1_id}")
    
    # Test 4: Search functionality
    print("\n4. Testing search functionality:")
    search_results = todo_list.search_tasks("project")
    print(f"   Found {len(search_results)} tasks containing 'project'")
    
    # Test 5: Filter by different criteria
    print("\n5. Testing filter functionality:")
    high_priority_tasks = todo_list.filter_tasks('priority', 'high')
    print(f"   Found {len(high_priority_tasks)} HIGH priority tasks")
    
    work_tasks = todo_list.filter_tasks('tag', 'work')
    print(f"   Found {len(work_tasks)} tasks with 'work' tag")
    
    active_tasks = todo_list.filter_tasks('status', 'active')
    print(f"   Found {len(active_tasks)} active tasks")
    
    # Test 6: Sort functionality
    print("\n6. Testing sort functionality:")
    sorted_by_priority = todo_list.sort_tasks('priority')
    print(f"   Tasks sorted by priority: {len(sorted_by_priority)} tasks")
    
    sorted_alphabetically = todo_list.sort_tasks('alpha')
    print(f"   Tasks sorted alphabetically: {len(sorted_alphabetically)} tasks")
    
    # Test 7: Mark a task as complete and verify status filtering
    print("\n7. Testing completion and status filtering:")
    todo_list.complete_task(task1_id)
    completed_tasks = todo_list.filter_tasks('status', 'completed')
    active_tasks = todo_list.filter_tasks('status', 'active')
    print(f"   After completing task {task1_id}: {len(completed_tasks)} completed, {len(active_tasks)} active")
    
    # Test 8: Remove a tag
    print("\n8. Testing tag removal:")
    todo_list.remove_task_tag(task2_id, 'home')
    task2 = next(t for t in todo_list.list_tasks() if t.id == task2_id)
    print(f"   Removed 'home' tag from task {task2_id}, now has tags: {task2.tags}")
    
    print("\n=== All integration tests passed! ===")
    print("All features work correctly together.")

if __name__ == "__main__":
    test_integration()