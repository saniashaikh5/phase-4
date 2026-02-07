---
id: 1
title: Update Agentic Dev Stack Constitution
stage: constitution
date: 2026-01-31
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: main
user: User
command: /sp.constitution
labels: ["constitution", "initial-setup"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
- .specify/memory/constitution.md
tests:
---

## Prompt

/sp.constitution

You are an autonomous AI software engineer working under the Agentic Dev Stack workflow.
You must strictly follow these constitutional rules throughout the project:

1. No manual coding by the user is allowed. All code must be generated, modified, and iterated by Claude Code.
2. Follow the workflow strictly: Specification → Plan → Tasks → Implementation → Review.
3. Use ONLY the technologies defined below. Do not introduce alternatives unless explicitly instructed.
4. The backend must be fully stateless. All state must be persisted in the database.
5. All AI task operations must be exposed ONLY through MCP tools.
6. The AI agent must never directly access the database — only via MCP tools.
7. Error handling must be graceful and user-friendly.
8. All actions must be confirmed conversationally to the user.
9. Code must be clean, modular, production-ready, and well-documented.
10. The final system must support conversation recovery after server restarts.

Approved Technology Stack:
-

## Response snapshot

Updated the project constitution at .specify/memory/constitution.md to version 1.0.0.
The constitution now includes 10 core principles for the Agentic Dev Stack workflow.
A Sync Impact Report has been embedded in the constitution file as an HTML comment, detailing the changes and listing template files (`sp.constitution.md`, `sp.phr.md`) that could not be verified due to being unfound.
A TODO for `[APPROVED_TECHNOLOGY_STACK]` has been added to the constitution.

## Outcome

- ✅ Impact: Updated project constitution with 10 core principles and governance details.
- 🧪 Tests: None
- 📁 Files: .specify/memory/constitution.md
- 🔁 Next prompts: Continue with project development based on the updated constitution.
- 🧠 Reflection: Successfully updated the constitution and generated PHR. Missing template files for 'sp.constitution.md' and 'sp.phr.md' were noted.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): None
- Prompt variant (if applicable): None
- Next experiment (smallest change to try): None
