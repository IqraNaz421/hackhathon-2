# CLI Contract: Todo Application

## Command Structure
The application follows the pattern: `todo [command] [arguments]`

## Available Commands

### `add` - Add a new task
**Usage**: `todo add <task_description>`
**Arguments**:
- `task_description` (required): String describing the task
**Output**: Success message with assigned ID or error message
**Example**: `todo add "Buy groceries"`
**Expected Output**: `Task added successfully: "Buy groceries" (ID: 1)`

### `list` - List all tasks
**Usage**: `todo list`
**Arguments**: None
**Output**: Formatted table of all tasks with ID, status, and description
**Example**: `todo list`
**Expected Output**:
```
ID  Status      Description
--  ----------  -------------
1   Incomplete  Buy groceries
2   Complete    Complete project
```

### `complete` - Mark task as complete
**Usage**: `todo complete <task_id>`
**Arguments**:
- `task_id` (required): Integer ID of the task to mark complete
**Output**: Success message or error message
**Example**: `todo complete 1`
**Expected Output**: `Task 1 marked as complete`

### `incomplete` - Mark task as incomplete
**Usage**: `todo incomplete <task_id>`
**Arguments**:
- `task_id` (required): Integer ID of the task to mark incomplete
**Output**: Success message or error message
**Example**: `todo incomplete 1`
**Expected Output**: `Task 1 marked as incomplete`

### `update` - Update task description
**Usage**: `todo update <task_id> <new_description>`
**Arguments**:
- `task_id` (required): Integer ID of the task to update
- `new_description` (required): New string description for the task
**Output**: Success message or error message
**Example**: `todo update 1 "Buy groceries and cook dinner"`
**Expected Output**: `Task 1 updated successfully`

### `delete` - Delete a task
**Usage**: `todo delete <task_id>`
**Arguments**:
- `task_id` (required): Integer ID of the task to delete
**Output**: Success message or error message
**Example**: `todo delete 1`
**Expected Output**: `Task 1 deleted successfully`

### `--help` - Show help
**Usage**: `todo --help`
**Arguments**: None
**Output**: Help text showing all available commands
**Example**: `todo --help`

## Error Handling
All commands should return appropriate error messages when:
- Invalid task ID is provided
- Required arguments are missing
- Command syntax is incorrect

## Exit Codes
- 0: Success
- 1: General error
- 2: Usage error (incorrect command syntax)