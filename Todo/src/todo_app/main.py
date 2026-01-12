"""
Main entry point for the todo application.
"""

from .services.todo_service import TodoService
from .cli.console_interface import ConsoleInterface


def main():
    """
    Main function to run the todo application.
    """
    print("Welcome to the Todo App!")
    
    # Initialize services
    todo_service = TodoService()
    console_interface = ConsoleInterface(todo_service)
    
    # Main application loop
    running = True
    while running:
        try:
            user_input = input("Enter command: ").strip()
            running = console_interface.parse_command(user_input)
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except EOFError:
            print("\nGoodbye!")
            break
    
    print("Goodbye!")


if __name__ == "__main__":
    main()