# The Evolution of Todo - MVP

A simple, in-memory console-based todo application built with Python.

## Features

- Add new tasks with titles and optional descriptions
- View all tasks with their completion status
- Mark tasks as complete/incomplete
- Update existing tasks
- Delete tasks
- Simple command-line interface

## Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. Install dependencies using UV:
   ```bash
   uv sync
   ```

3. Run the application:
   ```bash
   python -m src.todo_app.main
   ```

## Usage

Once the application starts, you'll see a prompt where you can enter commands:

### Available Commands

- `add "Title" "Description"` - Add a new task
  Example: `add "Buy groceries" "Milk, bread, eggs"`

- `list` - View all tasks
  Shows all tasks with ID, status ([ ] incomplete, [X] complete), title, and description

- `toggle <id>` - Mark task as complete/incomplete
  Example: `toggle 1`

- `update <id> "New Title" "New Description"` - Update task
  Example: `update 1 "Updated title" "Updated description"`

- `delete <id>` - Delete task
  Example: `delete 1`

- `quit` - Exit the application

### Example Session

```
Welcome to the Todo App!
Enter command: add "Buy groceries" "Milk, bread, eggs"
Task added with ID: 1
Enter command: add "Walk the dog"
Task added with ID: 2
Enter command: list
ID  | Status   | Title                | Description
------------------------------------------------------------
1   | [ ]      | Buy groceries        | Milk, bread, eggs
2   | [ ]      | Walk the dog         |
Enter command: toggle 1
Task 1 marked as complete
Enter command: list
ID  | Status   | Title                | Description
------------------------------------------------------------
1   | [X]      | Buy groceries        | Milk, bread, eggs
2   | [ ]      | Walk the dog         |
Enter command: quit
Goodbye!
```

## Error Handling

The application handles the following error cases:

- Invalid command: Shows error message and prompts again
- Invalid task ID: Shows "Task not found" message
- Empty title when adding: Shows validation error
- Malformed command: Shows usage instructions

## Architecture

The application follows a clean architecture with separation of concerns:

- **Models**: Contains the Task entity with validation logic
- **Services**: Contains the TodoService with business logic
- **CLI**: Contains the ConsoleInterface for handling user input/output
- **Main**: Entry point with the application loop

## Development

This project was built using spec-driven development with Spec-Kit Plus and Qwen for code generation, ensuring a clean, modular structure with type hints and no external dependencies.