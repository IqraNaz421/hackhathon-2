"""Service layer for the CLI Todo Application."""

from typing import List, Optional
from .models import Task, TaskList
from .exceptions import TaskNotFoundError


class TaskService:
    """Provides business logic for task management."""

    def __init__(self):
        """Initialize the task service with an in-memory task list."""
        self.task_list = TaskList()

    def add_task(self, title: str) -> Task:
        """Add a new task with the given title."""
        try:
            return self.task_list.add_task(title)
        except ValueError as e:
            raise ValueError(f"Cannot add task: {str(e)}")

    def list_tasks(self) -> List[Task]:
        """Get all tasks in the list."""
        return self.task_list.get_all_tasks()

    def get_task(self, task_id: int) -> Task:
        """Get a specific task by its ID."""
        try:
            return self.task_list.get_task(task_id)
        except ValueError:
            raise TaskNotFoundError(f"Task with ID {task_id} not found")

    def mark_complete(self, task_id: int) -> Task:
        """Mark a task as complete."""
        try:
            return self.task_list.update_task(task_id, is_completed=True)
        except ValueError:
            raise TaskNotFoundError(f"Task with ID {task_id} not found")

    def mark_incomplete(self, task_id: int) -> Task:
        """Mark a task as incomplete."""
        try:
            return self.task_list.update_task(task_id, is_completed=False)
        except ValueError:
            raise TaskNotFoundError(f"Task with ID {task_id} not found")

    def update_task(self, task_id: int, title: str) -> Task:
        """Update a task's title."""
        try:
            return self.task_list.update_task(task_id, title=title)
        except ValueError as e:
            if "not found" in str(e).lower():
                raise TaskNotFoundError(f"Task with ID {task_id} not found")
            else:
                raise ValueError(f"Cannot update task: {str(e)}")

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by its ID."""
        success = self.task_list.delete_task(task_id)
        if not success:
            raise TaskNotFoundError(f"Task with ID {task_id} not found")
        return success