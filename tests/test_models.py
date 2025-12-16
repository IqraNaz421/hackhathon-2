"""Unit tests for the Task model."""

import pytest
from src.todo_app.models import Task


def test_task_creation():
    """Test that a task can be created with valid data."""
    task = Task(id=1, title="Test task")

    assert task.id == 1
    assert task.title == "Test task"
    assert task.is_completed is False


def test_task_creation_with_status():
    """Test that a task can be created with initial status."""
    task = Task(id=1, title="Test task", is_completed=True)

    assert task.id == 1
    assert task.title == "Test task"
    assert task.is_completed is True


def test_task_title_validation():
    """Test that empty task titles are rejected."""
    with pytest.raises(ValueError, match="Task title cannot be empty"):
        Task(id=1, title="")

    with pytest.raises(ValueError, match="Task title cannot be empty"):
        Task(id=1, title="   ")


def test_task_id_validation():
    """Test that invalid task IDs are rejected."""
    with pytest.raises(ValueError, match="Task ID must be a positive integer"):
        Task(id=0, title="Test task")

    with pytest.raises(ValueError, match="Task ID must be a positive integer"):
        Task(id=-1, title="Test task")


def test_task_status_validation():
    """Test that invalid task status values are rejected."""
    with pytest.raises(ValueError, match="Task status must be a boolean"):
        Task(id=1, title="Test task", is_completed="invalid")