# Data Model: The Evolution of Todo - MVP

## Task Entity

### Attributes
- **id**: int (auto-incremented, required, unique)
- **title**: str (required, 1-200 characters)
- **description**: str (optional, 0-500 characters)
- **completed**: bool (default: False)

### Validation Rules
- Title must be 1-200 characters (non-empty)
- Description, if provided, must be 0-500 characters
- ID must be unique within the application
- ID must be positive integer

### State Transitions
- `incomplete` → `completed`: When toggle command is executed on incomplete task
- `completed` → `incomplete`: When toggle command is executed on completed task

## TodoList Collection

### Attributes
- **tasks**: List[Task] (collection of Task entities)
- **next_id**: int (next available ID for new tasks, starts at 1)

### Operations
- **add_task(title: str, description: str = None)** → Task: Creates and adds a new task
- **get_all_tasks()** → List[Task]: Returns all tasks
- **get_task_by_id(task_id: int)** → Task: Returns specific task or raises error
- **update_task(task_id: int, title: str = None, description: str = None)** → Task: Updates task fields
- **delete_task(task_id: int)** → bool: Removes task, returns success status
- **toggle_task(task_id: int)** → Task: Toggles completion status