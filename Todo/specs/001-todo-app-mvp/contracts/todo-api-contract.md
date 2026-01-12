# API Contract: The Evolution of Todo - MVP

## Command Line Interface

### Commands

#### Add Task
- **Command**: `add "title" "description"`
- **Parameters**: 
  - title (required): String, 1-200 characters
  - description (optional): String, 0-500 characters
- **Success Response**: "Task added with ID: {id}"
- **Error Responses**:
  - "Error: Title cannot be empty"
  - "Error: Title too long (max 200 chars)"

#### List Tasks
- **Command**: `list`
- **Parameters**: None
- **Success Response**: Formatted table of all tasks with ID, status, title, and description
- **Error Response**: "No tasks found" (when list is empty)

#### Toggle Task
- **Command**: `toggle {id}`
- **Parameters**: 
  - id (required): Integer, existing task ID
- **Success Response**: "Task {id} marked as {complete|incomplete}"
- **Error Response**: "Error: Task with ID {id} not found"

#### Update Task
- **Command**: `update {id} "title" "description"`
- **Parameters**: 
  - id (required): Integer, existing task ID
  - title (optional): String, 1-200 characters
  - description (optional): String, 0-500 characters
- **Success Response**: "Task {id} updated successfully"
- **Error Responses**:
  - "Error: Task with ID {id} not found"
  - "Error: Title cannot be empty"

#### Delete Task
- **Command**: `delete {id}`
- **Parameters**: 
  - id (required): Integer, existing task ID
- **Success Response**: "Task {id} deleted successfully"
- **Error Response**: "Error: Task with ID {id} not found"

#### Quit Application
- **Command**: `quit`
- **Parameters**: None
- **Success Response**: Exits the application

### Error Handling
- All commands return user-friendly error messages
- Invalid commands return usage instructions
- Non-existent task IDs return "Task not found" message
- Validation errors return specific validation messages

### Data Format
- Task ID: Positive integer, auto-incremented
- Title: Required string, 1-200 characters
- Description: Optional string, 0-500 characters
- Completed: Boolean (default: False)