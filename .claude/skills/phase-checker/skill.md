# Skill: phase-checker

## Description
Track and show progress for the current hackathon phase.

## Usage
Triggers: When user asks for "status", "progress", or "what's next".

## Logic
1. Analyze `specs/` and `history/` to determine active feature/phase.
2. Calculate completion % based on finished tasks in `tasks.md`.
3. Evaluate days remaining based on hackathon schedule (if defined).
4. Identify the next pending task in `tasks.md`.

## Output Format
- Completion Status: [X]%
- Progress Checklist: [Items]
- Deadline Warning: [Days]
- Next Immediate Action: [Task]
