from src.todo import TodoList, Priority

# Test the new functionality
todo_list = TodoList()

# Add a task
task_id = todo_list.add_task('Test task', 'Test description', Priority.MEDIUM, ['test', 'important'])
print('Added task ' + str(task_id))

# Test the list functionality with the new format
from src.main import list_tasks
print('\nTesting list functionality with new format:')
list_tasks(todo_list)

# Test with no tasks
print('\nTesting with no tasks:')
empty_todo_list = TodoList()
list_tasks(empty_todo_list)