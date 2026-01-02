# Quickstart: Phase I - MVP

## Running the Application
To start the interactive CLI:

```bash
python src/app.py
```

## Menu Options
1. **Add Task**: Prompts for a description.
2. **View Tasks**: Lists all current tasks with ID and Status.
3. **Toggle Status**: Prompts for an ID to mark complete/incomplete.
4. **Update Task**: Prompts for an ID and a new description.
5. **Delete Task**: Prompts for an ID to remove.
6. **Exit**: Terminate the application (all data will be cleared).

## Testing
Run the test suite using pytest:

```bash
pytest tests/
```
