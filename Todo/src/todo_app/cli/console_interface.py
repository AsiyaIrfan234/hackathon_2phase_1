"""
ConsoleInterface for handling user input/output.
"""

import re
from typing import Optional
from ..services.todo_service import TodoService


class ConsoleInterface:
    """
    Class for handling user input/output in the console interface.
    """
    
    def __init__(self, todo_service: TodoService):
        """
        Initialize the ConsoleInterface with a TodoService.
        
        Args:
            todo_service: The service to handle task operations
        """
        self.todo_service = todo_service
    
    def display_tasks(self, tasks):
        """
        Display tasks in a formatted table.
        
        Args:
            tasks: List of tasks to display
        """
        if not tasks:
            print("No tasks found")
            return
        
        print(f"{'ID':<3} | {'Status':<8} | {'Title':<20} | {'Description'}")
        print("-" * 60)
        for task in tasks:
            status = "[X]" if task.completed else "[ ]"
            title = task.title[:17] + "..." if len(task.title) > 20 else task.title
            desc = task.description[:20] + "..." if task.description and len(task.description) > 20 else (task.description or "")
            print(f"{task.id:<3} | {status:<8} | {title:<20} | {desc}")
    
    def handle_add_command(self, args: str) -> Optional[str]:
        """
        Handle the add command to create a new task.

        Args:
            args: Arguments for the add command (title and optional description)

        Returns:
            Optional[str]: Success message or error message
        """
        # Parse arguments to extract title and description
        # This regex handles quoted strings
        pattern = r'"([^"]*)"'
        matches = re.findall(pattern, args)

        if len(matches) == 0:
            return "Error: Title cannot be empty. Usage: add \"title\" \"optional description\""

        title = matches[0]
        description = matches[1] if len(matches) > 1 else None

        try:
            task = self.todo_service.add_task(title, description)
            return f"Task added with ID: {task.id}"
        except ValueError as e:
            return f"Error: {str(e)}"
        except Exception as e:
            return f"Unexpected error occurred: {str(e)}"
    
    def handle_list_command(self) -> Optional[str]:
        """
        Handle the list command to display all tasks.
        
        Returns:
            Optional[str]: Success message or error message
        """
        tasks = self.todo_service.get_all_tasks()
        self.display_tasks(tasks)
        return None
    
    def handle_toggle_command(self, args: str) -> Optional[str]:
        """
        Handle the toggle command to change task completion status.

        Args:
            args: Arguments for the toggle command (task ID)

        Returns:
            Optional[str]: Success message or error message
        """
        if not args.strip():
            return "Error: Task ID is required. Usage: toggle <id>"

        try:
            task_id = int(args.strip())
            task = self.todo_service.toggle_task(task_id)
            status = "complete" if task.completed else "incomplete"
            return f"Task {task_id} marked as {status}"
        except ValueError as e:
            if "invalid literal" in str(e):
                return "Error: Invalid task ID. Usage: toggle <id>"
            else:
                return f"Error: {str(e)}"
        except Exception as e:
            return f"Unexpected error occurred: {str(e)}"
    
    def handle_update_command(self, args: str) -> Optional[str]:
        """
        Handle the update command to modify a task.

        Args:
            args: Arguments for the update command (task ID, title, and optional description)

        Returns:
            Optional[str]: Success message or error message
        """
        if not args.strip():
            return "Error: Arguments required. Usage: update <id> \"title\" \"optional description\""

        # Parse arguments to extract ID, title and description
        pattern = r'"([^"]*)"'
        matches = re.findall(pattern, args)

        if len(matches) < 1:  # Need at least ID and title
            return "Error: Invalid arguments. Usage: update <id> \"title\" \"optional description\""

        try:
            # Extract ID from the beginning of args
            id_match = re.match(r'(\d+)\s+', args)
            if not id_match:
                return "Error: Invalid task ID. Usage: update <id> \"title\" \"optional description\""

            task_id = int(id_match.group(1))
            title = matches[0]  # First quoted string after ID
            description = matches[1] if len(matches) > 1 else None  # Second quoted string if exists
        except ValueError:
            return "Error: Invalid task ID. Usage: update <id> \"title\" \"optional description\""

        try:
            task = self.todo_service.update_task(task_id, title, description)
            return f"Task {task_id} updated successfully"
        except ValueError as e:
            return f"Error: {str(e)}"
        except Exception as e:
            return f"Unexpected error occurred: {str(e)}"
    
    def handle_delete_command(self, args: str) -> Optional[str]:
        """
        Handle the delete command to remove a task.

        Args:
            args: Arguments for the delete command (task ID)

        Returns:
            Optional[str]: Success message or error message
        """
        if not args.strip():
            return "Error: Task ID is required. Usage: delete <id>"

        try:
            task_id = int(args.strip())
            success = self.todo_service.delete_task(task_id)
            if success:
                return f"Task {task_id} deleted successfully"
            else:
                return f"Error: Task with ID {task_id} not found"
        except ValueError:
            return "Error: Invalid task ID. Usage: delete <id>"
        except Exception as e:
            return f"Unexpected error occurred: {str(e)}"
    
    def parse_command(self, user_input: str):
        """
        Parse user input and execute the appropriate command.
        
        Args:
            user_input: Raw user input string
            
        Returns:
            bool: True if the application should continue, False to quit
        """
        user_input = user_input.strip()
        
        if not user_input:
            return True  # Continue running
        
        # Split command and arguments
        parts = user_input.split(' ', 1)
        command = parts[0].lower()
        args = parts[1] if len(parts) > 1 else ""
        
        if command == "add":
            result = self.handle_add_command(args)
            if result:
                print(result)
        elif command == "list":
            self.handle_list_command()
        elif command == "toggle":
            result = self.handle_toggle_command(args)
            if result:
                print(result)
        elif command == "update":
            result = self.handle_update_command(args)
            if result:
                print(result)
        elif command == "delete":
            result = self.handle_delete_command(args)
            if result:
                print(result)
        elif command == "quit":
            return False  # Stop running
        else:
            print(f"Unknown command: {command}. Available commands: add, list, toggle, update, delete, quit")
        
        return True  # Continue running