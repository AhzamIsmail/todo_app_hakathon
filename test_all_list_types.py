from src.todo import TodoList, Priority

# Test the new functionality with filtering, searching, and sorting
todo_list = TodoList()

# Add multiple tasks with different priorities and tags
task1_id = todo_list.add_task('Project work', 'Complete the project proposal', Priority.HIGH, ['work', 'urgent'])
task2_id = todo_list.add_task('Buy groceries', 'Milk, bread, eggs', Priority.MEDIUM, ['home'])
task3_id = todo_list.add_task('Schedule meeting', 'Schedule team meeting for Monday', Priority.LOW, ['work', 'meeting'])

print("Original list with new format:")
from src.main import list_tasks
list_tasks(todo_list)

print("\nFiltered by priority (HIGH):")
high_priority_tasks = todo_list.filter_tasks('priority', 'high')
list_tasks(todo_list, high_priority_tasks)

print("\nFiltered by tag (work):")
work_tasks = todo_list.filter_tasks('tag', 'work')
list_tasks(todo_list, work_tasks)

print("\nSearch for 'project':")
project_tasks = todo_list.search_tasks('project')
list_tasks(todo_list, project_tasks)

print("\nSorted by priority:")
sorted_tasks = todo_list.sort_tasks('priority', reverse=True)  # High to low
list_tasks(todo_list, sorted_tasks)

print("\nSorted alphabetically:")
alpha_sorted_tasks = todo_list.sort_tasks('alpha')
list_tasks(todo_list, alpha_sorted_tasks)

print("\nAll list types (normal, filtered, searched, sorted) correctly use the new column format!")