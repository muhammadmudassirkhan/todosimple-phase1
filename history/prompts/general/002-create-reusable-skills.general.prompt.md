---
id: 2
title: Create 3 reusable skills for hackathon-master
stage: general
date: 2025-12-31
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: user
command: none
labels: [skills, hackathon-master, setup]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .claude/skills/spec-generator/skill.md
 - .claude/skills/phase-checker/skill.md
 - .claude/skills/code-validator/skill.md
tests:
 - none
---

## Prompt

Skills: Create 3 reusable skills for hackathon-master agent:

## Skill 1: spec-generator
**Purpose:** Auto-generate feature specifications
**Input:** Feature name, phase number, description
**Output:** Complete markdown spec with user story, acceptance criteria, test cases
**Location:** `skills/spec-generator/skill.md`

## Skill 2: phase-checker
**Purpose:** Show progress and next steps
**Output:** Completion %, checklist, days remaining, next action
**Location:** `skills/phase-checker/skill.md`

## Skill 3: code-validator
**Purpose:** Verify code matches spec
**Output:** Compliance %, missing features, warnings
**Location:** `skills/code-validator/skill.md`

Create all 3 skills now.

## Response snapshot

Created three reusable skills for the hackathon-master agent in `.claude/skills/`.

1. spec-generator
2. phase-checker
3. code-validator

## Outcome

- ✅ Impact: Established core automation skills for hackathon management.
- 🧪 Tests: none
- 📁 Files: .claude/skills/spec-generator/skill.md, .claude/skills/phase-checker/skill.md, .claude/skills/code-validator/skill.md
- 🔁 Next prompts: none
- 🧠 Reflection: Skills are well-defined and follow the specified structure.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): n/a
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): n/a
