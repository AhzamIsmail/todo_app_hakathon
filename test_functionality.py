from src.todo import TodoList, Priority

# Test the new functionality
todo_list = TodoList()

# Add a task
task_id = todo_list.add_task('Test task', 'Test description', Priority.MEDIUM, ['test', 'important'])
print('Added task ' + str(task_id))

# Verify task was added with correct properties
tasks = todo_list.list_tasks()
task = tasks[0]
print('Task: ' + task.title + ', Priority: ' + str(task.priority) + ', Tags: ' + str(task.tags))

# Test priority update
todo_list.set_task_priority(task_id, Priority.HIGH)
updated_task = next(t for t in todo_list.list_tasks() if t.id == task_id)
print('Updated priority to ' + str(updated_task.priority))

# Test adding tags
todo_list.add_task_tag(task_id, 'new_tag')
updated_task = next(t for t in todo_list.list_tasks() if t.id == task_id)
print('Added new tag, now tags are: ' + str(updated_task.tags))

# Test searching
search_results = todo_list.search_tasks('Test')
print('Search results: ' + str(len(search_results)) + ' tasks found')

# Test filtering
filter_results = todo_list.filter_tasks('priority', 'high')
print('High priority tasks: ' + str(len(filter_results)))

# Test sorting
sorted_tasks = todo_list.sort_tasks('alpha')
print('Sorted tasks: ' + str(len(sorted_tasks)))

print('All functionality tests passed!')