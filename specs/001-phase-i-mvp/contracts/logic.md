# Internal Logic Contracts: Phase I - MVP

## TaskManager (manager.py)

The `TaskManager` class is responsible for the in-memory list and ID generation.

### `add_task(description: str) -> Task`
- **Input**: User-provided task name.
- **Output**: Returns the created `Task` object.
- **Error**: Raises `ValueError` if description is empty.

### `get_all_tasks() -> List[Task]`
- **Output**: Returns the current list of all tasks.

### `update_task_description(task_id: int, new_description: str) -> None`
- **Error**: Raises `TaskNotFoundError` if ID is invalid.

### `toggle_task_status(task_id: int) -> None`
- **Action**: Flips `is_completed`.
- **Error**: Raises `TaskNotFoundError` if ID is invalid.

### `delete_task(task_id: int) -> None`
- **Action**: Removes the task from the list.
- **Error**: Raises `TaskNotFoundError` if ID is invalid.
