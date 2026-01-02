from models import Task

class TaskNotFoundError(Exception):
    """Raised when a task with a specific ID is not found."""
    pass

class TaskManager:
    """Manages the in-memory list of tasks and ID generation."""
    def __init__(self):
        self.tasks = []
        self._next_id = 1

    def add_task(self, description: str) -> Task:
        """Adds a new task to the list with a unique sequential ID."""
        if not description or not description.strip():
            raise ValueError("Task description cannot be empty.")

        task = Task(self._next_id, description.strip())
        self.tasks.append(task)
        self._next_id += 1
        return task

    def get_all_tasks(self):
        """Returns the current list of all tasks."""
        return self.tasks

    def _get_task_by_id(self, task_id: int) -> Task:
        """Internal helper to find a task by ID."""
        for task in self.tasks:
            if task.id == task_id:
                return task
        raise TaskNotFoundError(f"Task with ID {task_id} not found.")

    def update_task_description(self, task_id: int, new_description: str) -> None:
        """Updates the description of an existing task."""
        if not new_description or not new_description.strip():
            raise ValueError("Task description cannot be empty.")

        task = self._get_task_by_id(task_id)
        task.description = new_description.strip()

    def toggle_task_status(self, task_id: int) -> None:
        """Switches the task status between Complete and Incomplete."""
        task = self._get_task_by_id(task_id)
        task.is_completed = not task.is_completed

    def delete_task(self, task_id: int) -> None:
        """Removes a task from the list by ID."""
        task = self._get_task_by_id(task_id)
        self.tasks.remove(task)
