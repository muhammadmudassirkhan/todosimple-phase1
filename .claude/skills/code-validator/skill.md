# Skill: code-validator

## Description
Verify implemented code matches the provided specification.

## Usage
Triggers: After coding tasks or before marking a feature "completed".

## Logic
1. Cross-reference files modified with the acceptance criteria in `spec.md`.
2. check for implementation of all specified error paths.
3. Validate against the project constitution (Code Standards).
4. Identify any missing features or non-compliant sections.

## Output Format
- Compliance Score: [X]%
- Missing Features/Requirements: [List]
- Warnings/Adherence Issues: [List]
