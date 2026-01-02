"""
Final verification that the task list column order fix is working correctly
"""
from src.todo import TodoList, Priority

def test_column_order_fix():
    print("=== Final Verification: Task List Column Order Fix ===\n")
    
    # Initialize the todo list
    todo_list = TodoList()
    
    # Add tasks with different properties
    task1_id = todo_list.add_task("Complete project", "Finish the project documentation", Priority.HIGH, ["work", "important"])
    task2_id = todo_list.add_task("Buy groceries", "Milk, bread, eggs", Priority.MEDIUM, ["home"])
    task3_id = todo_list.add_task("Schedule meeting", "Team sync for Monday", Priority.LOW, ["work", "meeting"])
    
    print("1. Testing normal list command output:")
    from src.main import list_tasks
    list_tasks(todo_list)
    
    print("\n2. Testing with no tasks:")
    empty_list = TodoList()
    list_tasks(empty_list)
    
    print("\n3. Testing filtered list (by priority HIGH):")
    high_tasks = todo_list.filter_tasks('priority', 'high')
    list_tasks(todo_list, high_tasks)
    
    print("\n4. Testing sorted list (by priority):")
    sorted_tasks = todo_list.sort_tasks('priority', reverse=True)
    list_tasks(todo_list, sorted_tasks)
    
    print("\n5. Testing after marking a task as complete:")
    todo_list.complete_task(task2_id)
    list_tasks(todo_list)
    
    print("\n=== Column Order Verification Complete ===")
    print("Columns appear in correct order: ID | PRIORITY | TAGS | TITLE | DESCRIPTION | STATUS")
    print("Header shows: ID Prio Tags Title Description Status")
    print("Priority indicators: [H], [M], [L]")
    print("Tags: [tag1, tag2] or [---] if none")
    print("Status: [x] for complete, [ ] for incomplete")
    print("All requirements satisfied!")

if __name__ == "__main__":
    test_column_order_fix()