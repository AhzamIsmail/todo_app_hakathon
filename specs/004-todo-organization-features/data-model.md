# Data Model: Todo Organization & Usability Features

## Updated Task Entity

### Task (Enhanced)
Represents a single todo item with organization features.

```python
from dataclasses import dataclass
from typing import List, Optional
from enum import Enum

class Priority(Enum):
    LOW = "low"
    MEDIUM = "medium"  # Default
    HIGH = "high"

@dataclass
class Task:
    id: int
    title: str
    description: str = ""
    completed: bool = False
    priority: Priority = Priority.MEDIUM  # Default to medium
    tags: List[str] = None  # List of tags, default to empty list
    
    def __post_init__(self):
        if self.tags is None:
            self.tags = []
```

### Fields
- **id**: Unique identifier for the task (int)
- **title**: Task title (str)
- **description**: Task description (str, optional)
- **completed**: Completion status (bool)
- **priority**: Priority level (Priority enum: low, medium, high; default: medium)
- **tags**: List of tags associated with the task (List[str], default: empty list)

### Validation Rules
- Priority must be one of the defined enum values (low, medium, high)
- Tags must be strings (no validation for content, but should be non-empty)
- Task ID must be unique within the TodoList

### State Transitions
- Priority can be changed from any level to any other level
- Tags can be added, removed, or replaced
- Completed status can be toggled (true/false)
- Title and description can be updated

## TodoList Class Extensions

### Enhanced TodoList
Manages a collection of Task objects with additional organization features.

```python
from typing import List, Optional, Callable
from enum import Enum

class FilterType(Enum):
    STATUS = "status"
    PRIORITY = "priority"
    TAG = "tag"

class SortType(Enum):
    PRIORITY = "priority"
    ALPHA = "alpha"  # Alphabetical by title
    ID = "id"  # By task ID

class TodoList:
    # ... existing methods ...
    
    def set_task_priority(self, task_id: int, priority: Priority) -> bool:
        """Set the priority of a task by ID. Returns True if successful."""
        pass
    
    def add_task_tag(self, task_id: int, tag: str) -> bool:
        """Add a tag to a task by ID. Returns True if successful."""
        pass
    
    def remove_task_tag(self, task_id: int, tag: str) -> bool:
        """Remove a tag from a task by ID. Returns True if successful."""
        pass
    
    def search_tasks(self, keyword: str) -> List[Task]:
        """Search tasks by keyword in title or description (case-insensitive)."""
        pass
    
    def filter_tasks(self, filter_type: FilterType, filter_value) -> List[Task]:
        """Filter tasks by status, priority, or tag."""
        pass
    
    def sort_tasks(self, sort_type: SortType, reverse: bool = False) -> List[Task]:
        """Sort tasks by priority, alphabetically, or by ID."""
        pass
```

### New Methods
- `set_task_priority()`: Updates the priority of a specific task
- `add_task_tag()`: Adds a tag to a task
- `remove_task_tag()`: Removes a tag from a task
- `search_tasks()`: Finds tasks containing a keyword
- `filter_tasks()`: Filters tasks based on criteria
- `sort_tasks()`: Sorts tasks based on criteria