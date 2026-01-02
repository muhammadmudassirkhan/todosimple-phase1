class Task:
    """Represents an individual work item within the application."""
    def __init__(self, task_id: int, description: str):
        self.id = task_id
        self.description = description
        self.is_completed = False

    def __repr__(self):
        status = "Done" if self.is_completed else "Todo"
        return f"[{self.id}] {self.description} ({status})"
