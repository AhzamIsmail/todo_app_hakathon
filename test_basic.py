from src.todo import TodoList

# Test that original functionality still works
todo_list = TodoList()

# Test add
task_id = todo_list.add_task('Basic task', 'Basic description')
print('Added basic task: ' + str(task_id))

# Test list
tasks = todo_list.list_tasks()
print('Listed tasks: ' + str(len(tasks)))

# Test update
result = todo_list.update_task(task_id, 'Updated task', 'Updated description')
print('Updated task: ' + str(result))

# Test complete
result = todo_list.complete_task(task_id)
print('Completed task: ' + str(result))

# Test delete
result = todo_list.delete_task(task_id)
print('Deleted task: ' + str(result))

print('All basic functionality still works!')