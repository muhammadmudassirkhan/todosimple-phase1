---
id: 3
title: Connect hackathon-master with skills and workflows
stage: general
date: 2025-12-31
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: user
command: none
labels: [integration, hackathon-master, workflows]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .claude/agents/hackathon-master.md
tests:
 - none
---

## Prompt

Skills: Connect hackathon-master agent with the 3 skills:

## Workflows Needed

**Workflow 1: Implement Feature**
User says "implement [feature]" → Agent calls spec-generator → Creates spec → Codes it → Calls code-validator → Shows results

**Workflow 2: Check Status**
User says "status" → Agent calls phase-checker → Shows progress

**Workflow 3: Review Phase**
User says "review" → Validates all features → Creates submission checklist

## Test
After setup, test with:
```
start phase 1
implement add task
status
review
```

Set up integration now.

## Response snapshot

Integrated the 3 skills (spec-generator, phase-checker, code-validator) and their respective workflows into the `hackathon-master` agent configuration.

## Outcome

- ✅ Impact: Enabled automated SDD workflows for the hackathon-master agent.
- 🧪 Tests: none (Configuration update)
- 📁 Files: .claude/agents/hackathon-master.md
- 🔁 Next prompts: Testing the new commands.
- 🧠 Reflection: The agent now has explicit instructions on how to leverage the newly created skills.

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): n/a
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): n/a
