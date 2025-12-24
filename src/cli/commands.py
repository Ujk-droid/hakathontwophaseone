import argparse
import sys
import logging
from typing import Optional
try:
    from managers.task_manager import TaskManager
    from storage.json_storage import JSONStorage
except ImportError:
    from src.managers.task_manager import TaskManager
    from src.storage.json_storage import JSONStorage


class CLICommands:
    """
    Handles CLI command execution for the todo application.
    """

    def __init__(self, task_manager: TaskManager, storage: JSONStorage):
        self.task_manager = task_manager
        self.storage = storage
        # Set up logging
        self.logger = logging.getLogger(__name__)
        self.logger.setLevel(logging.INFO)
        if not self.logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
            handler.setFormatter(formatter)
            self.logger.addHandler(handler)

    def add_task(self, title: str, description: Optional[str] = None) -> None:
        """
        Add a new task.

        Args:
            title: Title of the task
            description: Optional description of the task
        """
        try:
            self.logger.info(f"Adding task: title='{title}', description='{description}'")
            task = self.task_manager.add_task(title, description)
            print(f"Task added successfully! ID: {task.id}")
            self.logger.info(f"Task added with ID: {task.id}")

            # Save the updated tasks to storage
            tasks = self.task_manager.get_all_tasks()
            self.storage.save_tasks(tasks)
            self.logger.info("Tasks saved to storage")
        except ValueError as e:
            self.logger.error(f"Error adding task: {e}")
            print(f"Error adding task: {e}")
            sys.exit(1)

    def list_tasks(self, status: Optional[str] = None) -> None:
        """
        List all tasks or filter by status.

        Args:
            status: Optional status to filter by ('todo', 'in_progress', 'done')
        """
        try:
            if status:
                self.logger.info(f"Listing tasks with status: {status}")
                if status not in ["todo", "in_progress", "done"]:
                    self.logger.error(f"Invalid status: {status}")
                    print("Error: Status must be one of: 'todo', 'in_progress', 'done'")
                    sys.exit(1)
                tasks = self.task_manager.get_tasks_by_status(status)
            else:
                self.logger.info("Listing all tasks")
                tasks = self.task_manager.get_all_tasks()

            if not tasks:
                print("No tasks found.")
                return

            print("\nID  | Status      | Title")
            print("-" * 50)
            for task in tasks:
                status_display = task.status.replace("_", " ").title()
                print(f"{task.id:<3} | {status_display:<11} | {task.title}")
                if task.description:
                    print(f"    |             | Description: {task.description}")
                print()
        except ValueError as e:
            self.logger.error(f"Error listing tasks: {e}")
            print(f"Error listing tasks: {e}")
            sys.exit(1)

    def update_task(self, task_id: int, title=None, description=None) -> None:
        """
        Update an existing task.

        Args:
            task_id: ID of the task to update
            title: New title (optional)
            description: New description (optional)
        """
        try:
            self.logger.info(f"Updating task ID: {task_id}, title='{title}', description='{description}'")
            # Use the sentinel value directly
            try:
                from managers.task_manager import TaskManager
            except ImportError:
                from src.managers.task_manager import TaskManager
            # In argparse, if an argument is not provided, it's set to None
            # We need to determine if the user explicitly provided None or if it was not provided at all
            # For CLI usage, if the argument is provided, it will have a non-None value
            # If not provided, it will be None
            title_param = title if title is not None else TaskManager._NOT_SET
            description_param = description if description is not None else TaskManager._NOT_SET

            task = self.task_manager.update_task(task_id, title_param, description_param)
            if task:
                print(f"Task {task_id} updated successfully!")
                self.logger.info(f"Task {task_id} updated successfully")

                # Save the updated tasks to storage
                tasks = self.task_manager.get_all_tasks()
                self.storage.save_tasks(tasks)
                self.logger.info("Tasks saved to storage")
            else:
                self.logger.error(f"Task with ID {task_id} not found")
                print(f"Task with ID {task_id} not found.")
                sys.exit(1)
        except ValueError as e:
            self.logger.error(f"Error updating task: {e}")
            print(f"Error updating task: {e}")
            sys.exit(1)

    def delete_task(self, task_id: int) -> None:
        """
        Delete a task by ID.

        Args:
            task_id: ID of the task to delete
        """
        self.logger.info(f"Deleting task ID: {task_id}")
        success = self.task_manager.delete_task(task_id)
        if success:
            print(f"Task {task_id} deleted successfully!")
            self.logger.info(f"Task {task_id} deleted successfully")

            # Save the updated tasks to storage
            tasks = self.task_manager.get_all_tasks()
            self.storage.save_tasks(tasks)
            self.logger.info("Tasks saved to storage")
        else:
            self.logger.error(f"Task with ID {task_id} not found")
            print(f"Task with ID {task_id} not found.")
            sys.exit(1)

    def complete_task(self, task_id: int) -> None:
        """
        Mark a task as complete.

        Args:
            task_id: ID of the task to mark as complete
        """
        self.logger.info(f"Marking task ID {task_id} as complete")
        success = self.task_manager.mark_task_complete(task_id)
        if success:
            print(f"Task {task_id} marked as complete!")
            self.logger.info(f"Task {task_id} marked as complete")

            # Save the updated tasks to storage
            tasks = self.task_manager.get_all_tasks()
            self.storage.save_tasks(tasks)
            self.logger.info("Tasks saved to storage")
        else:
            self.logger.error(f"Task with ID {task_id} not found")
            print(f"Task with ID {task_id} not found.")
            sys.exit(1)

    def incomplete_task(self, task_id: int) -> None:
        """
        Mark a task as incomplete.

        Args:
            task_id: ID of the task to mark as incomplete
        """
        self.logger.info(f"Marking task ID {task_id} as incomplete")
        success = self.task_manager.mark_task_incomplete(task_id)
        if success:
            print(f"Task {task_id} marked as incomplete!")
            self.logger.info(f"Task {task_id} marked as incomplete")

            # Save the updated tasks to storage
            tasks = self.task_manager.get_all_tasks()
            self.storage.save_tasks(tasks)
            self.logger.info("Tasks saved to storage")
        else:
            self.logger.error(f"Task with ID {task_id} not found")
            print(f"Task with ID {task_id} not found.")
            sys.exit(1)

    def run(self) -> None:
        """
        Parse command line arguments and execute the appropriate command.
        """
        parser = argparse.ArgumentParser(
            description="A command-line application for managing personal to-do items"
        )

        subparsers = parser.add_subparsers(dest="command", help="Available commands")

        # Add command
        add_parser = subparsers.add_parser("add", help="Add a new task")
        add_parser.add_argument("title", help="Title of the task")
        add_parser.add_argument("--description", "-d", help="Description of the task")

        # List command
        list_parser = subparsers.add_parser("list", help="List all tasks")
        list_parser.add_argument(
            "--status",
            choices=["todo", "in_progress", "done"],
            help="Filter tasks by status"
        )

        # Update command
        update_parser = subparsers.add_parser("update", help="Update a task")
        update_parser.add_argument("id", type=int, help="ID of the task to update")
        update_parser.add_argument("--title", help="New title for the task")
        update_parser.add_argument("--description", "-d", help="New description for the task")

        # Delete command
        delete_parser = subparsers.add_parser("delete", help="Delete a task")
        delete_parser.add_argument("id", type=int, help="ID of the task to delete")

        # Complete command
        complete_parser = subparsers.add_parser("complete", help="Mark a task as complete")
        complete_parser.add_argument("id", type=int, help="ID of the task to mark as complete")

        # Incomplete command
        incomplete_parser = subparsers.add_parser("incomplete", help="Mark a task as incomplete")
        incomplete_parser.add_argument("id", type=int, help="ID of the task to mark as incomplete")

        args = parser.parse_args()

        # Load tasks from storage at startup
        try:
            tasks = self.storage.load_tasks()
            # For simplicity, we'll replace the in-memory tasks with loaded ones
            # In a real implementation, we'd need to handle ID conflicts appropriately
            self.task_manager._tasks = tasks
            if tasks:
                # Set next ID to be one more than the highest existing ID
                max_id = max(task.id for task in tasks) if tasks else 0
                self.task_manager._next_id = max_id + 1
            self.logger.info(f"Loaded {len(tasks)} tasks from storage")
        except IOError as e:
            self.logger.warning(f"Could not load tasks from storage: {e}")
            print(f"Warning: Could not load tasks from storage: {e}")
            print("Starting with empty task list.")

        # Execute the appropriate command
        if args.command == "add":
            self.add_task(args.title, args.description)
        elif args.command == "list":
            self.list_tasks(args.status)
        elif args.command == "update":
            self.update_task(args.id, args.title, args.description)
        elif args.command == "delete":
            self.delete_task(args.id)
        elif args.command == "complete":
            self.complete_task(args.id)
        elif args.command == "incomplete":
            self.incomplete_task(args.id)
        elif args.command is None:
            parser.print_help()
        else:
            self.logger.error(f"Unknown command: {args.command}")
            print(f"Unknown command: {args.command}")
            parser.print_help()