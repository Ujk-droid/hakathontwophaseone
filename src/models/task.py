from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional


@dataclass
class Task:
    """
    Represents a task in the todo application.

    Attributes:
        id: Unique identifier for the task
        title: Title of the task (required)
        description: Optional description of the task
        status: Current status of the task ('todo', 'in_progress', 'done')
        created_date: Date when the task was created
        completed_date: Date when the task was marked as completed (optional)
    """
    id: int
    title: str
    description: Optional[str] = None
    status: str = "todo"  # Default status is 'todo'
    created_date: str = field(default_factory=lambda: datetime.now().isoformat())
    completed_date: Optional[str] = None

    def __post_init__(self):
        """Validate the task after initialization."""
        self.validate()

    def validate(self):
        """Validate the task attributes."""
        if not self.title or len(self.title.strip()) == 0:
            raise ValueError("Title is required and cannot be empty")

        if len(self.title) > 200:
            raise ValueError("Title must be 200 characters or less")

        if self.description and len(self.description) > 1000:
            raise ValueError("Description must be 1000 characters or less")

        if self.status not in ["todo", "in_progress", "done"]:
            raise ValueError("Status must be one of: 'todo', 'in_progress', 'done'")

    def validate_for_update(self, title=None, description=None):
        """Validate the task attributes for updates."""
        # Use current values if new values are not provided
        check_title = title if title is not None else self.title
        check_description = description if description is not None else self.description

        if title is not None:  # Only validate title if it's being updated
            if not check_title or len(check_title.strip()) == 0:
                raise ValueError("Title is required and cannot be empty")

            if len(check_title) > 200:
                raise ValueError("Title must be 200 characters or less")

        if description is not None:  # Only validate description if it's being updated
            if check_description and len(check_description) > 1000:
                raise ValueError("Description must be 1000 characters or less")

    def mark_complete(self):
        """Mark the task as complete."""
        self.status = "done"
        self.completed_date = datetime.now().isoformat()

    def mark_incomplete(self):
        """Mark the task as incomplete."""
        self.status = "todo"
        self.completed_date = None

    def to_dict(self):
        """Convert the task to a dictionary representation."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "status": self.status,
            "created_date": self.created_date,
            "completed_date": self.completed_date
        }

    @classmethod
    def from_dict(cls, data):
        """Create a Task instance from a dictionary."""
        return cls(
            id=data["id"],
            title=data["title"],
            description=data.get("description"),
            status=data.get("status", "todo"),
            created_date=data.get("created_date", datetime.now().isoformat()),
            completed_date=data.get("completed_date")
        )