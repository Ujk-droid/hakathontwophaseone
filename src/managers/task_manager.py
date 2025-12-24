from typing import List, Optional
try:
    from models.task import Task
except ImportError:
    from src.models.task import Task


class TaskManager:
    """
    Manages the collection of tasks, providing CRUD operations.
    """

    # Sentinel value to distinguish between None and not provided
    _NOT_SET = object()

    def __init__(self):
        self._tasks: List[Task] = []
        self._next_id = 1

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Add a new task to the collection.

        Args:
            title: Title of the task
            description: Optional description of the task

        Returns:
            The newly created Task object
        """
        # Validate inputs
        if not title or len(title.strip()) == 0:
            raise ValueError("Title is required and cannot be empty")

        if len(title) > 200:
            raise ValueError("Title must be 200 characters or less")

        if description and len(description) > 1000:
            raise ValueError("Description must be 1000 characters or less")

        # Create a new task with a unique ID
        task = Task(
            id=self._next_id,
            title=title.strip(),
            description=description,
            status="todo"
        )

        # Add to the collection
        self._tasks.append(task)

        # Increment the ID counter for the next task
        self._next_id += 1

        return task

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks in the collection.

        Returns:
            List of all Task objects
        """
        return self._tasks.copy()

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID.

        Args:
            task_id: ID of the task to retrieve

        Returns:
            The Task object if found, None otherwise
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def get_tasks_by_status(self, status: str) -> List[Task]:
        """
        Get all tasks with a specific status.

        Args:
            status: Status to filter by ('todo', 'in_progress', 'done')

        Returns:
            List of Task objects with the specified status
        """
        if status not in ["todo", "in_progress", "done"]:
            raise ValueError("Status must be one of: 'todo', 'in_progress', 'done'")

        return [task for task in self._tasks if task.status == status]

    def update_task(self, task_id: int, title: Optional[str] = _NOT_SET,
                   description: Optional[str] = _NOT_SET) -> Optional[Task]:
        """
        Update an existing task.

        Args:
            task_id: ID of the task to update
            title: New title (optional, use None to clear)
            description: New description (optional, use None to clear)

        Returns:
            The updated Task object if found, None otherwise
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return None

        # Validate and update title if provided
        if title is not self._NOT_SET:
            if title is not None:
                task.validate_for_update(title=title)
                task.title = title.strip()
            else:
                # Allow setting title to None if we want to support that in the future
                # For now, we don't allow title to be None
                task.title = title

        # Validate and update description if provided
        if description is not self._NOT_SET:
            if description is not None:
                task.validate_for_update(description=description)
                task.description = description
            else:
                # Set description to None
                task.description = description

        return task

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: ID of the task to delete

        Returns:
            True if the task was found and deleted, False otherwise
        """
        task = self.get_task_by_id(task_id)
        if task:
            self._tasks.remove(task)
            return True
        return False

    def mark_task_complete(self, task_id: int) -> bool:
        """
        Mark a task as complete.

        Args:
            task_id: ID of the task to mark as complete

        Returns:
            True if the task was found and marked complete, False otherwise
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.mark_complete()
            return True
        return False

    def mark_task_incomplete(self, task_id: int) -> bool:
        """
        Mark a task as incomplete.

        Args:
            task_id: ID of the task to mark as incomplete

        Returns:
            True if the task was found and marked incomplete, False otherwise
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.mark_incomplete()
            return True
        return False