"""Command-line interface for the CLI Todo Application."""

import sys
from typing import List
from .services import TaskService
from .exceptions import TaskNotFoundError


class TodoCLI:
    """Command-line interface for the todo application with interactive menu."""

    def __init__(self):
        """Initialize the CLI with a task service."""
        self.service = TaskService()

    def run_interactive(self):
        """Run the interactive menu interface."""
        print("Welcome to the CLI Todo Application!")

        while True:
            # Display menu
            print("\n" + "="*40)
            print("1. Add Task")
            print("2. View Task")
            print("3. List Tasks")
            print("4. Update Task")
            print("5. Delete Task")
            print("6. Complete Task")
            print("7. Exit")
            print("="*40)

            try:
                choice = input("Enter your choice: ").strip()

                if choice == '1':
                    self._add_task_interactive()
                elif choice == '2':
                    self._view_task_interactive()
                elif choice == '3':
                    self._list_tasks_interactive()
                elif choice == '4':
                    self._update_task_interactive()
                elif choice == '5':
                    self._delete_task_interactive()
                elif choice == '6':
                    self._complete_task_interactive()
                elif choice == '7':
                    print("Goodbye!")
                    break
                else:
                    print("Invalid choice, please try again.")
                    input("Press Enter to return to the main menu...")

            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except Exception as e:
                print(f"Error: {str(e)}")
                input("Press Enter to return to the main menu...")

    def _add_task_interactive(self):
        """Interactive task addition."""
        try:
            title = input("Enter task description: ").strip()
            if not title:
                print("Task description cannot be empty.")
                input("Press Enter to return to the main menu...")
                return

            task = self.service.add_task(title)
            print(f"Task added successfully: \"{task.title}\" (ID: {task.id})")
        except Exception as e:
            print(f"Error adding task: {str(e)}")
        input("Press Enter to return to the main menu...")

    def _view_task_interactive(self):
        """Interactive task viewing."""
        try:
            task_id = int(input("Enter task ID: "))
            task = self.service.get_task(task_id)
            print(f"\nTask Details:")
            print(f"ID: {task.id}")
            print(f"Description: {task.title}")
            print(f"Status: {'Complete' if task.is_completed else 'Incomplete'}")
        except ValueError:
            print("Invalid task ID. Please enter a number.")
        except TaskNotFoundError as e:
            print(f"Task with ID {task_id} does not exist.")
        except Exception as e:
            print(f"Error: {str(e)}")
        input("Press Enter to return to the main menu...")

    def _list_tasks_interactive(self):
        """Interactive task listing."""
        try:
            tasks = self.service.list_tasks()

            if not tasks:
                print("\nNo tasks in the list.")
            else:
                print("\n" + "-"*50)
                print(f"{'ID':<4} {'Description':<30} {'Status':<12}")
                print("-"*50)
                for task in tasks:
                    status = "Complete" if task.is_completed else "Incomplete"
                    print(f"{task.id:<4} {task.title:<30} {status:<12}")
                print("-"*50)
        except Exception as e:
            print(f"Error: {str(e)}")
        input("Press Enter to return to the main menu...")

    def _update_task_interactive(self):
        """Interactive task updating."""
        try:
            task_id = int(input("Enter task ID to update: "))
            title = input("Enter new task description: ").strip()
            if not title:
                print("Task description cannot be empty.")
                input("Press Enter to return to the main menu...")
                return

            task = self.service.update_task(task_id, title)
            print(f"Task {task.id} updated successfully: \"{task.title}\"")
        except ValueError:
            print("Invalid task ID. Please enter a number.")
        except TaskNotFoundError as e:
            print(f"Task with ID {task_id} does not exist.")
        except Exception as e:
            print(f"Error: {str(e)}")
        input("Press Enter to return to the main menu...")

    def _delete_task_interactive(self):
        """Interactive task deletion."""
        try:
            task_id = int(input("Enter task ID to delete: "))
            self.service.delete_task(task_id)
            print(f"Task {task_id} deleted successfully")
        except ValueError:
            print("Invalid task ID. Please enter a number.")
        except TaskNotFoundError as e:
            print(f"Task with ID {task_id} does not exist.")
        except Exception as e:
            print(f"Error: {str(e)}")
        input("Press Enter to return to the main menu...")

    def _complete_task_interactive(self):
        """Interactive task completion."""
        try:
            task_id = int(input("Enter task ID to mark as complete: "))
            task = self.service.mark_complete(task_id)
            print(f"Task {task.id} marked as complete")
        except ValueError:
            print("Invalid task ID. Please enter a number.")
        except TaskNotFoundError as e:
            print(f"Task with ID {task_id} does not exist.")
        except Exception as e:
            print(f"Error: {str(e)}")
        input("Press Enter to return to the main menu...")

    def run(self, args=None):
        """Run the CLI application - if no args provided, run interactive mode."""
        if args is None:
            args = sys.argv[1:]

        # If no arguments are provided, run interactive mode
        if not args:
            self.run_interactive()
        else:
            # For backward compatibility with command-line arguments
            self._run_with_args(args)

    def _run_with_args(self, args: List[str]):
        """Run with command-line arguments (for backward compatibility)."""
        if len(args) < 1:
            self.run_interactive()
            return

        command = args[0]

        try:
            if command == 'add' and len(args) >= 2:
                title = ' '.join(args[1:])
                task = self.service.add_task(title)
                print(f"Task added successfully: \"{task.title}\" (ID: {task.id})")
            elif command == 'list':
                self._handle_list()
            elif command == 'complete' and len(args) >= 2:
                task_id = int(args[1])
                task = self.service.mark_complete(task_id)
                print(f"Task {task.id} marked as complete")
            elif command == 'incomplete' and len(args) >= 2:
                task_id = int(args[1])
                task = self.service.mark_incomplete(task_id)
                print(f"Task {task.id} marked as incomplete")
            elif command == 'update' and len(args) >= 3:
                task_id = int(args[1])
                title = ' '.join(args[2:])
                task = self.service.update_task(task_id, title)
                print(f"Task {task.id} updated successfully")
            elif command == 'delete' and len(args) >= 2:
                task_id = int(args[1])
                self.service.delete_task(task_id)
                print(f"Task {task_id} deleted successfully")
            elif command in ['-h', '--help']:
                self._show_help()
                sys.exit(0)
            else:
                print("Invalid command. Use --help for available commands.", file=sys.stderr)
                sys.exit(1)
        except ValueError:
            print("Invalid task ID. Please enter a number.", file=sys.stderr)
            sys.exit(1)
        except TaskNotFoundError as e:
            print(f"Task with ID {task_id} does not exist.", file=sys.stderr)
            sys.exit(1)
        except Exception as e:
            print(f"Error: {str(e)}", file=sys.stderr)
            sys.exit(1)

    def _handle_list(self):
        """Handle the list command to display all tasks."""
        tasks = self.service.list_tasks()

        if not tasks:
            print("No tasks in the list.")
            return

        # Print header
        print(f"{'ID':<4} {'Status':<12} {'Description'}")
        print(f"{'--':<4} {'-'*12:<12} {'-'*20}")

        # Print each task
        for task in tasks:
            status = "Complete" if task.is_completed else "Incomplete"
            print(f"{task.id:<4} {status:<12} {task.title}")

    def _show_help(self):
        """Show help information."""
        print("""Usage:
  python -m src.todo_app                    # Interactive mode
  python -m src.todo_app add "description"  # Add a task
  python -m src.todo_app list               # List all tasks
  python -m src.todo_app complete 1         # Mark task as complete
  python -m src.todo_app incomplete 1       # Mark task as incomplete
  python -m src.todo_app update 1 "desc"    # Update task description
  python -m src.todo_app delete 1           # Delete a task
""")