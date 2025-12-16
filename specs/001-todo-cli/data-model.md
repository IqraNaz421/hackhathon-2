# Data Model: CLI Todo Application

## Task Entity

**Name**: Task
**Purpose**: Represents a single todo item in the application

### Fields
- `id` (int): Unique identifier for the task, auto-incremented
- `title` (str): The task description/title provided by the user
- `is_completed` (bool): Status indicator showing if the task is complete (default: False)

### Validation Rules
- `id` must be a positive integer
- `title` must not be empty or None
- `is_completed` must be a boolean value

### State Transitions
- Default state: `is_completed = False` (incomplete)
- Transition to complete: `is_completed = True` via complete operation
- Transition to incomplete: `is_completed = False` via incomplete operation

### Relationships
- None (standalone entity)

## TaskList Entity

**Name**: TaskList
**Purpose**: Collection container for managing multiple Task entities in memory

### Fields
- `tasks` (list[Task]): Internal storage of Task objects
- `next_id` (int): Counter for generating unique IDs for new tasks

### Validation Rules
- `tasks` must be a list containing only Task objects
- `next_id` must be a positive integer that increments with each new task

### State Transitions
- Initialization: Empty list with `next_id = 1`
- Add task: New Task added to list, `next_id` incremented
- Remove task: Task removed from list, `next_id` remains unchanged
- Update task: Task properties modified in place
- Mark complete/incomplete: Task status updated in place