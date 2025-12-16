"""Integration tests for the CLI."""

import sys
from io import StringIO
from unittest.mock import patch
import pytest
from src.todo_app.cli import TodoCLI


def test_add_task_cli():
    """Test adding a task via CLI."""
    cli = TodoCLI()

    # Clear any existing tasks by creating a fresh CLI instance
    # Add a task
    with patch('sys.stdout', new=StringIO()) as fake_out:
        cli.run(['add', 'Test', 'task'])
        output = fake_out.getvalue()

    assert 'Task added successfully' in output
    assert 'Test task' in output


def test_list_tasks_cli_empty():
    """Test listing tasks when the list is empty."""
    cli = TodoCLI()

    with patch('sys.stdout', new=StringIO()) as fake_out:
        cli.run(['list'])
        output = fake_out.getvalue()

    assert 'No tasks in the list.' in output


def test_list_tasks_cli_with_items():
    """Test listing tasks when there are items in the list."""
    cli = TodoCLI()

    # Add a task first
    with patch('sys.stdout', new=StringIO()):
        cli.run(['add', 'First', 'task'])

    # Now list tasks
    with patch('sys.stdout', new=StringIO()) as fake_out:
        cli.run(['list'])
        output = fake_out.getvalue()

    assert 'First task' in output
    assert 'Incomplete' in output


def test_complete_task_cli():
    """Test marking a task as complete via CLI."""
    cli = TodoCLI()

    # Add a task first
    with patch('sys.stdout', new=StringIO()) as fake_out_add:
        cli.run(['add', 'Test', 'task'])
        add_output = fake_out_add.getvalue()

    # Extract task ID from the add output
    # The output should contain "Task added successfully: "Test task" (ID: 1)"
    import re
    match = re.search(r'\(ID: (\d+)\)', add_output)
    assert match, "Could not extract task ID from add output"
    task_id = match.group(1)

    # Mark as complete
    with patch('sys.stdout', new=StringIO()) as fake_out:
        cli.run(['complete', task_id])
        complete_output = fake_out.getvalue()

    assert f'Task {task_id} marked as complete' in complete_output


def test_incomplete_task_cli():
    """Test marking a task as incomplete via CLI."""
    cli = TodoCLI()

    # Add and complete a task first
    with patch('sys.stdout', new=StringIO()) as fake_out_add:
        cli.run(['add', 'Test', 'task'])
        add_output = fake_out_add.getvalue()

    # Extract task ID
    import re
    match = re.search(r'\(ID: (\d+)\)', add_output)
    assert match, "Could not extract task ID from add output"
    task_id = match.group(1)

    # Mark as complete first
    with patch('sys.stdout', new=StringIO()):
        cli.run(['complete', task_id])

    # Then mark as incomplete
    with patch('sys.stdout', new=StringIO()) as fake_out:
        cli.run(['incomplete', task_id])
        incomplete_output = fake_out.getvalue()

    assert f'Task {task_id} marked as incomplete' in incomplete_output


def test_update_task_cli():
    """Test updating a task via CLI."""
    cli = TodoCLI()

    # Add a task first
    with patch('sys.stdout', new=StringIO()) as fake_out_add:
        cli.run(['add', 'Original', 'task'])
        add_output = fake_out_add.getvalue()

    # Extract task ID
    import re
    match = re.search(r'\(ID: (\d+)\)', add_output)
    assert match, "Could not extract task ID from add output"
    task_id = match.group(1)

    # Update the task
    with patch('sys.stdout', new=StringIO()) as fake_out:
        cli.run(['update', task_id, 'Updated', 'task'])
        update_output = fake_out.getvalue()

    assert f'Task {task_id} updated successfully' in update_output


def test_delete_task_cli():
    """Test deleting a task via CLI."""
    cli = TodoCLI()

    # Add a task first
    with patch('sys.stdout', new=StringIO()) as fake_out_add:
        cli.run(['add', 'Test', 'task'])
        add_output = fake_out_add.getvalue()

    # Extract task ID
    import re
    match = re.search(r'\(ID: (\d+)\)', add_output)
    assert match, "Could not extract task ID from add output"
    task_id = match.group(1)

    # Delete the task
    with patch('sys.stdout', new=StringIO()) as fake_out:
        cli.run(['delete', task_id])
        delete_output = fake_out.getvalue()

    assert f'Task {task_id} deleted successfully' in delete_output


def test_error_handling_invalid_task_id():
    """Test CLI error handling for invalid task ID."""
    cli = TodoCLI()

    with patch('sys.stderr', new=StringIO()) as fake_err:
        with pytest.raises(SystemExit):
            cli.run(['complete', '999'])
        error_output = fake_err.getvalue()

    assert 'Error:' in error_output


def test_help_command():
    """Test that help information is displayed."""
    cli = TodoCLI()

    # This should trigger the parser's help
    with pytest.raises(SystemExit):
        cli.run(['--help'])