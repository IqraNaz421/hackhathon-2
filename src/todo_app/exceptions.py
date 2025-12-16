"""Custom exceptions for the CLI Todo Application."""


class TaskNotFoundError(Exception):
    """Raised when a task with a specific ID is not found."""
    pass


class InvalidTaskDataError(Exception):
    """Raised when task data is invalid."""
    pass