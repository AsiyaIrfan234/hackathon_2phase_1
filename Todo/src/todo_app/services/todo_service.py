"""
TodoService for managing task operations.
"""

from typing import List, Optional
from ..models.task import Task


class TodoService:
    """
    Service class for managing task operations in memory.
    """
    
    def __init__(self):
        """Initialize the TodoService with an empty list of tasks and starting ID counter."""
        self.tasks: List[Task] = []
        self.next_id: int = 1
    
    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """
        Creates and adds a new task.
        
        Args:
            title: Required title of the task (1-200 characters)
            description: Optional description of the task (0-500 characters)
            
        Returns:
            Task: The newly created task with auto-incremented ID
        """
        task = Task(
            task_id=self.next_id,
            title=title,
            description=description
        )
        self.tasks.append(task)
        self.next_id += 1
        return task
    
    def get_all_tasks(self) -> List[Task]:
        """
        Returns all tasks.
        
        Returns:
            List[Task]: List of all tasks
        """
        return self.tasks.copy()  # Return a copy to prevent external modification
    
    def get_task_by_id(self, task_id: int) -> Task:
        """
        Returns specific task or raises error.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            Task: The task with the specified ID

        Raises:
            ValueError: If no task with the specified ID exists
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError(f"Invalid task ID: {task_id}. Task ID must be a positive integer.")

        for task in self.tasks:
            if task.id == task_id:
                return task
        raise ValueError(f"Task with ID {task_id} not found")
    
    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Task:
        """
        Updates task fields.
        
        Args:
            task_id: The ID of the task to update
            title: New title (optional)
            description: New description (optional)
            
        Returns:
            Task: The updated task
            
        Raises:
            ValueError: If no task with the specified ID exists
        """
        task = self.get_task_by_id(task_id)
        
        if title is not None:
            task.title = task._validate_title(title)
        if description is not None:
            task.description = task._validate_description(description)
        
        return task
    
    def delete_task(self, task_id: int) -> bool:
        """
        Removes task, returns success status.
        
        Args:
            task_id: The ID of the task to delete
            
        Returns:
            bool: True if the task was successfully deleted, False otherwise
        """
        for i, task in enumerate(self.tasks):
            if task.id == task_id:
                del self.tasks[i]
                return True
        return False
    
    def toggle_task(self, task_id: int) -> Task:
        """
        Toggles completion status.
        
        Args:
            task_id: The ID of the task to toggle
            
        Returns:
            Task: The task with toggled completion status
            
        Raises:
            ValueError: If no task with the specified ID exists
        """
        task = self.get_task_by_id(task_id)
        task.completed = not task.completed
        return task