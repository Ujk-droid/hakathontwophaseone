import json
import os
from typing import List
try:
    from models.task import Task
except ImportError:
    from src.models.task import Task


class JSONStorage:
    """
    Handles storing and retrieving tasks from a JSON file.
    """

    def __init__(self, file_path: str = "tasks.json"):
        self.file_path = file_path

    def save_tasks(self, tasks: List[Task]) -> None:
        """
        Save a list of tasks to the JSON file.

        Args:
            tasks: List of Task objects to save
        """
        try:
            # Convert tasks to dictionary format
            tasks_data = [task.to_dict() for task in tasks]

            # Write to file
            with open(self.file_path, 'w', encoding='utf-8') as file:
                json.dump(tasks_data, file, indent=2)
        except IOError as e:
            raise IOError(f"Failed to save tasks to {self.file_path}: {str(e)}")

    def load_tasks(self) -> List[Task]:
        """
        Load tasks from the JSON file.

        Returns:
            List of Task objects loaded from the file
        """
        if not os.path.exists(self.file_path):
            return []

        try:
            with open(self.file_path, 'r', encoding='utf-8') as file:
                tasks_data = json.load(file)

            # Convert dictionary data back to Task objects
            tasks = [Task.from_dict(data) for data in tasks_data]

            # Update the next ID based on the highest ID in the loaded tasks
            if tasks:
                max_id = max(task.id for task in tasks)
                # This would typically be handled by the TaskManager, but we'll return the tasks as-is
                # The TaskManager would need to adjust its _next_id accordingly

            return tasks
        except (IOError, json.JSONDecodeError) as e:
            raise IOError(f"Failed to load tasks from {self.file_path}: {str(e)}")

    def backup_tasks(self) -> None:
        """
        Create a backup of the current tasks file.
        """
        if os.path.exists(self.file_path):
            backup_path = f"{self.file_path}.backup"
            try:
                with open(self.file_path, 'r', encoding='utf-8') as original:
                    content = original.read()

                with open(backup_path, 'w', encoding='utf-8') as backup:
                    backup.write(content)
            except IOError as e:
                raise IOError(f"Failed to create backup of {self.file_path}: {str(e)}")