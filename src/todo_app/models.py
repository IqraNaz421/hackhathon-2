"""Data models for the CLI Todo Application."""

from dataclasses import dataclass
from typing import List


@dataclass
class Task:
    """Represents a single todo task."""

    id: int
    title: str
    is_completed: bool = False

    def __post_init__(self):
        """Validate the task after initialization."""
        if not self.title or not self.title.strip():
            raise ValueError("Task title cannot be empty")
        if not isinstance(self.id, int) or self.id < 1:
            raise ValueError("Task ID must be a positive integer")
        if not isinstance(self.is_completed, bool):
            raise ValueError("Task status must be a boolean")


class TaskList:
    """Manages a collection of tasks in memory."""

    def __init__(self):
        """Initialize an empty task list with next ID counter."""
        self.tasks: List[Task] = []
        self._next_id: int = 1

    def add_task(self, title: str) -> Task:
        """Add a new task with the next available ID."""
        task = Task(id=self._next_id, title=title.strip())
        self.tasks.append(task)
        self._next_id += 1
        return task

    def get_task(self, task_id: int) -> Task:
        """Get a task by its ID."""
        for task in self.tasks:
            if task.id == task_id:
                return task
        raise ValueError(f"Task with ID {task_id} not found")

    def get_all_tasks(self) -> List[Task]:
        """Get all tasks in the list."""
        return self.tasks.copy()

    def update_task(self, task_id: int, title: str = None, is_completed: bool = None) -> Task:
        """Update a task's properties."""
        task = self.get_task(task_id)

        if title is not None:
            if not title or not title.strip():
                raise ValueError("Task title cannot be empty")
            task.title = title.strip()

        if is_completed is not None:
            if not isinstance(is_completed, bool):
                raise ValueError("Task status must be a boolean")
            task.is_completed = is_completed

        return task

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by its ID."""
        for i, task in enumerate(self.tasks):
            if task.id == task_id:
                del self.tasks[i]
                return True
        return False