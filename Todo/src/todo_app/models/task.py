"""
Task model for the todo application.
"""

from typing import Optional


class Task:
    """
    Represents a single todo item with an auto-incremented ID, title (required),
    description (optional), and completion status (boolean).
    """
    
    def __init__(self, task_id: int, title: str, description: Optional[str] = None, completed: bool = False):
        """
        Initialize a Task instance.
        
        Args:
            task_id: Unique identifier for the task
            title: Required title of the task (1-200 characters)
            description: Optional description of the task (0-500 characters)
            completed: Boolean indicating if the task is completed (default: False)
        """
        self.id = task_id
        self.title = self._validate_title(title)
        self.description = self._validate_description(description)
        self.completed = completed
    
    def _validate_title(self, title: str) -> str:
        """Validate the title according to the specification."""
        if not isinstance(title, str):
            raise ValueError("Title must be a string")
        if len(title.strip()) == 0:
            raise ValueError("Title cannot be empty")
        if len(title) > 200:
            raise ValueError("Title must be 200 characters or less")
        return title.strip()
    
    def _validate_description(self, description: Optional[str]) -> Optional[str]:
        """Validate the description according to the specification."""
        if description is None:
            return None
        if not isinstance(description, str):
            raise ValueError("Description must be a string")
        if len(description) > 500:
            raise ValueError("Description must be 500 characters or less")
        return description
    
    def __repr__(self):
        return f"Task(id={self.id}, title='{self.title}', description='{self.description}', completed={self.completed})"
    
    def __eq__(self, other):
        if not isinstance(other, Task):
            return False
        return (
            self.id == other.id
            and self.title == other.title
            and self.description == other.description
            and self.completed == other.completed
        )