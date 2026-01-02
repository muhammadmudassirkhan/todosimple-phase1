# Research: Phase I - MVP (Python Only)

## Decisions

### Decision 1: Task Storage Structure
- **Choice**: List of Objects (Python Classes)
- **Rationale**: Using a class for `Task` provides better type hinting and encapsulation than a dictionary. A list allows for simple append/remove operations which fit the O(N) scale of a CLI hackathon app.
- **Alternatives Considered**:
  - Dictionary with IDs as keys: Faster lookup but slightly more complex for simple list display.
  - SQLite: Rejected due to "No databases" and "No persistence" constraints.

### Decision 2: ID Generation Strategy
- **Choice**: Atomic counter in the TaskManager.
- **Rationale**: Since the app is single-user and in-memory, a simple integer counter that increments with each "Add" operation is sufficient and guaranteed unique for the session.
- **Alternatives Considered**:
  - UUID: Overkill for a local CLI app.
  - Length of list: Buggy if tasks are deleted (IDs would collide).

### Decision 3: CLI Implementation
- **Choice**: Simple `input()` loop with `if/elif` or `match/case`.
- **Rationale**: Python 3.10+ `match/case` provides clean syntax for menu navigation. Standard library `input()` is the simplest way to meet the "No external dependencies" constraint.
- **Alternatives Considered**:
  - `click` or `argparse`: Better for command-line arguments, but spec suggests a "menu-based CLI interaction flow" which is better handled by an interactive loop.

### Decision 4: Error Handling
- **Choice**: Custom Exception classes for domain errors (e.g., `TaskNotFoundError`).
- **Rationale**: Allows the manager to raise specific errors that the CLI layer can catch and format into user-friendly messages, maintaining separation of concerns.
- **Alternatives Considered**:
  - Returning `None` or boolean flags: Harder to debug and less expressive than exceptions.
