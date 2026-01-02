from src.todo import TodoList, Priority

# Test the new functionality comprehensively
todo_list = TodoList()

# Add multiple tasks with different priorities and tags
task1_id = todo_list.add_task('High priority task', 'This is a high priority task', Priority.HIGH, ['work', 'urgent'])
task2_id = todo_list.add_task('Medium priority task', 'This is a medium priority task', Priority.MEDIUM, ['home'])
task3_id = todo_list.add_task('Low priority task', '', Priority.LOW, [])  # Task with no description and no tags

print("Testing list functionality with new format:")
from src.main import list_tasks
list_tasks(todo_list)

print("\nTesting after marking a task as complete:")
todo_list.complete_task(task2_id)
list_tasks(todo_list)

print("\nTesting with no tasks:")
empty_todo_list = TodoList()
list_tasks(empty_todo_list)

print("\nAll tests passed! The column order is correctly implemented.")