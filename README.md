# CLI Todo Application

A simple command-line todo application built with Python.

## Features

- Add new tasks
- List all tasks with status
- Mark tasks as complete/incomplete
- Update task descriptions
- Delete tasks by ID

## Prerequisites

- Python 3.13+
- UV package manager

## Installation

1. Clone the repository
2. Install dependencies:
   ```bash
   uv sync
   ```

## Usage

### Interactive Mode (Recommended)
Run the application without arguments to enter the interactive menu:
```bash
uv run python -m src.todo_app
```

### Command-Line Mode
The application also supports command-line arguments:

#### Add a new task
```bash
uv run python -m src.todo_app add "Buy groceries"
```

#### List all tasks
```bash
uv run python -m src.todo_app list
```

#### Mark a task as complete
```bash
uv run python -m src.todo_app complete 1
```

#### Mark a task as incomplete
```bash
uv run python -m src.todo_app incomplete 1
```

#### Update a task description
```bash
uv run python -m src.todo_app update 1 "Buy groceries and cook dinner"
```

#### Delete a task
```bash
uv run python -m src.todo_app delete 1
```

#### Get help
```bash
uv run python -m src.todo_app --help
```

## Examples

### Command-Line Mode
```
$ uv run python -m src.todo_app add "Complete project proposal"
Task added successfully: "Complete project proposal" (ID: 1)

$ uv run python -m src.todo_app list
ID   Status       Description
--   ------------ -------------------------
1    Incomplete   Complete project proposal

$ uv run python -m src.todo_app complete 1
Task 1 marked as complete

$ uv run python -m src.todo_app list
ID   Status       Description
--   ------------ -------------------------
1    Complete     Complete project proposal
```

### Interactive Mode
```
$ uv run python -m src.todo_app
Welcome to the CLI Todo Application!

========================================
1. Add Task
2. View Task
3. List Tasks
4. Update Task
5. Delete Task
6. Complete Task
7. Exit
========================================
Enter your choice: 1
Enter task description: Complete project proposal
Task added successfully: "Complete project proposal" (ID: 1)
Press Enter to return to the main menu...
```

## Running Tests

```bash
uv run pytest
```

## Architecture

The application follows a clean architecture with:

- **Models** (`src/todo_app/models.py`): Data structures and validation
- **Services** (`src/todo_app/services.py`): Business logic
- **CLI** (`src/todo_app/cli.py`): Command-line interface
- **Exceptions** (`src/todo_app/exceptions.py`): Custom exception definitions

## Design Principles

- Command-Line First: All functionality accessible via CLI commands
- In-Memory State Management: Tasks stored only in memory during runtime
- Test-First Development: All functionality has corresponding tests
- Type Safety: All functions include type hints and clear docstrings
- Clean Architecture: Clear separation between CLI interface and core logic