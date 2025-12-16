"""Unit tests for the TaskService."""

import pytest
from src.todo_app.services import TaskService
from src.todo_app.exceptions import TaskNotFoundError


def test_add_task():
    """Test that a task can be added."""
    service = TaskService()

    task = service.add_task("Test task")

    assert task.id == 1
    assert task.title == "Test task"
    assert task.is_completed is False

    # Verify the task is in the list
    tasks = service.list_tasks()
    assert len(tasks) == 1
    assert tasks[0].id == 1
    assert tasks[0].title == "Test task"


def test_add_multiple_tasks():
    """Test that multiple tasks get sequential IDs."""
    service = TaskService()

    task1 = service.add_task("First task")
    task2 = service.add_task("Second task")

    assert task1.id == 1
    assert task2.id == 2


def test_list_tasks_empty():
    """Test that list_tasks returns empty list when no tasks exist."""
    service = TaskService()

    tasks = service.list_tasks()

    assert tasks == []


def test_list_tasks_with_items():
    """Test that list_tasks returns all tasks."""
    service = TaskService()

    service.add_task("First task")
    service.add_task("Second task")

    tasks = service.list_tasks()

    assert len(tasks) == 2
    assert tasks[0].id == 1
    assert tasks[0].title == "First task"
    assert tasks[1].id == 2
    assert tasks[1].title == "Second task"


def test_get_task():
    """Test that a specific task can be retrieved by ID."""
    service = TaskService()

    added_task = service.add_task("Test task")

    retrieved_task = service.get_task(added_task.id)

    assert retrieved_task.id == added_task.id
    assert retrieved_task.title == added_task.title
    assert retrieved_task.is_completed == added_task.is_completed


def test_get_task_not_found():
    """Test that getting a non-existent task raises an exception."""
    service = TaskService()

    with pytest.raises(TaskNotFoundError, match="Task with ID 99 not found"):
        service.get_task(99)


def test_mark_complete():
    """Test that a task can be marked as complete."""
    service = TaskService()

    task = service.add_task("Test task")
    assert task.is_completed is False

    completed_task = service.mark_complete(task.id)

    assert completed_task.is_completed is True


def test_mark_complete_not_found():
    """Test that marking a non-existent task as complete raises an exception."""
    service = TaskService()

    with pytest.raises(TaskNotFoundError, match="Task with ID 99 not found"):
        service.mark_complete(99)


def test_mark_incomplete():
    """Test that a task can be marked as incomplete."""
    service = TaskService()

    task = service.add_task("Test task")
    completed_task = service.mark_complete(task.id)
    assert completed_task.is_completed is True

    incomplete_task = service.mark_incomplete(task.id)

    assert incomplete_task.is_completed is False


def test_mark_incomplete_not_found():
    """Test that marking a non-existent task as incomplete raises an exception."""
    service = TaskService()

    with pytest.raises(TaskNotFoundError, match="Task with ID 99 not found"):
        service.mark_incomplete(99)


def test_update_task():
    """Test that a task can be updated."""
    service = TaskService()

    task = service.add_task("Original task")

    updated_task = service.update_task(task.id, "Updated task")

    assert updated_task.title == "Updated task"


def test_update_task_not_found():
    """Test that updating a non-existent task raises an exception."""
    service = TaskService()

    with pytest.raises(TaskNotFoundError, match="Task with ID 99 not found"):
        service.update_task(99, "Updated task")


def test_update_task_empty_title():
    """Test that updating a task with empty title raises an exception."""
    service = TaskService()

    task = service.add_task("Original task")

    with pytest.raises(ValueError, match="Cannot update task: Task title cannot be empty"):
        service.update_task(task.id, "")


def test_delete_task():
    """Test that a task can be deleted."""
    service = TaskService()

    task = service.add_task("Test task")

    result = service.delete_task(task.id)

    assert result is True

    # Verify task is no longer in the list
    tasks = service.list_tasks()
    assert len(tasks) == 0


def test_delete_task_not_found():
    """Test that deleting a non-existent task raises an exception."""
    service = TaskService()

    with pytest.raises(TaskNotFoundError, match="Task with ID 99 not found"):
        service.delete_task(99)