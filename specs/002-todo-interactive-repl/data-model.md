# Data Model: Todo App Interactive REPL

## Task Entity

**Description**: Represents a single todo item

**Fields**:
- `id`: int (auto-incrementing integer, unique identifier)
- `title`: str (task title, required)
- `description`: str (task description, optional, default: "")
- `completed`: bool (completion status, default: False)

**Validation Rules**:
- `id` must be a positive integer
- `title` must not be empty or None
- `completed` must be a boolean value

**State Transitions**:
- `incomplete` (completed=False) → `complete` (completed=True) when marked complete
- `complete` (completed=True) → `incomplete` (completed=False) when marked incomplete

## TodoList Entity

**Description**: Manages a collection of Task objects

**Fields**:
- `tasks`: List[Task] (collection of Task objects)
- `next_id`: int (next available ID for new tasks, starts at 1)

**Methods**:
- `add_task(title: str, description: str = "") -> Task`: Creates and adds a new Task
- `get_all_tasks() -> List[Task]`: Returns all tasks
- `get_task_by_id(task_id: int) -> Optional[Task]`: Finds task by ID
- `update_task(task_id: int, title: str = None, description: str = None) -> bool`: Updates task fields
- `delete_task(task_id: int) -> bool`: Removes task by ID
- `mark_complete(task_id: int) -> bool`: Marks task as complete
- `mark_incomplete(task_id: int) -> bool`: Marks task as incomplete

**Validation Rules**:
- Task IDs must exist when performing operations on them
- Task title cannot be empty when adding or updating
- Operations return boolean indicating success/failure

**State Transitions**:
- `tasks` collection grows when adding tasks
- `tasks` collection shrinks when deleting tasks
- Individual task completion state changes when marked complete/incomplete
- `next_id` increments after each new task is added