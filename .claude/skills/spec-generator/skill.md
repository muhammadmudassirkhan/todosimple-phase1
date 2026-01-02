# Skill: spec-generator

## Description
Auto-generate feature specifications based on SDD principles.

## Usage
Input: Feature name, phase number, description

## Logic
1. Contextualize the feature within the specified hackathon phase.
2. Generate a structured markdown specification including:
   - Feature Title
   - User Story (As a... I want... So that...)
   - Acceptance Criteria (List of testable outcomes)
   - Test Cases (Input/Steps -> Expected Result)
   - Success Criteria consistent with SDD.

## Output Format
Markdown file content ready for saving to `specs/<feature>/spec.md`.
