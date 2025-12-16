# Quickstart Guide: CLI Todo Application

## Prerequisites
- Python 3.13+
- UV package manager

## Setup
1. Clone the repository
2. Install dependencies: `uv sync`
3. Run the application: `uv run python -m src.todo_app.cli`

## Basic Usage

### Add a new task
```bash
python todo.py add "Buy groceries"
```

### List all tasks
```bash
python todo.py list
```

### Mark a task as complete
```bash
python todo.py complete 1
```

### Mark a task as incomplete
```bash
python todo.py incomplete 1
```

### Update a task description
```bash
python todo.py update 1 "Buy groceries and cook dinner"
```

### Delete a task
```bash
python todo.py delete 1
```

### Get help
```bash
python todo.py --help
```

## Expected Output Examples

### Adding a task:
```
Task added successfully: "Buy groceries" (ID: 1)
```

### Listing tasks:
```
ID  Status      Description
--  ----------  -------------
1   Incomplete  Buy groceries
2   Complete    Complete project
```

### Error handling:
```
Error: Task with ID 99 not found
```