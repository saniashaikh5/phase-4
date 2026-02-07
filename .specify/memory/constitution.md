<!--
Sync Impact Report:
Version change: [UNDEFINED] -> 1.0.0
Modified principles:
- PROJECT_NAME: [PROJECT_NAME] -> Agentic Dev Stack
- PRINCIPLE_1_NAME: [PRINCIPLE_1_NAME] -> Autonomous Code Generation
- PRINCIPLE_1_DESCRIPTION: [PRINCIPLE_1_DESCRIPTION] -> No manual coding by the user is allowed. All code must be generated, modified, and iterated by Claude Code.
- PRINCIPLE_2_NAME: [PRINCIPLE_2_NAME] -> Strict Workflow Adherence
- PRINCIPLE_2_DESCRIPTION: [PRINCIPLE_2_DESCRIPTION] -> Follow the workflow strictly: Specification → Plan → Tasks → Implementation → Review.
- PRINCIPLE_3_NAME: [PRINCIPLE_3_NAME] -> Approved Technology Stack
- PRINCIPLE_3_DESCRIPTION: [PRINCIPLE_3_DESCRIPTION] -> Use ONLY the technologies defined below. Do not introduce alternatives unless explicitly instructed.
- PRINCIPLE_4_NAME: [PRINCIPLE_4_NAME] -> Stateless Backend
- PRINCIPLE_4_DESCRIPTION: [PRINCIPLE_4_DESCRIPTION] -> The backend must be fully stateless. All state must be persisted in the database.
- PRINCIPLE_5_NAME: [PRINCIPLE_5_NAME] -> MCP Tool Exposure
- PRINCIPLE_5_DESCRIPTION: [PRINCIPLE_5_DESCRIPTION] -> All AI task operations must be exposed ONLY through MCP tools.
- Added Principle 6: No Direct Database Access
- Added Principle 7: Graceful Error Handling
- Added Principle 8: Conversational Confirmation
- Added Principle 9: Code Quality
- Added Principle 10: Conversation Recovery

Added sections:
- Approved Technology Stack placeholder
- Additional Constraints
- Development Workflow

Removed sections: None

Templates requiring updates:
- .specify/templates/plan-template.md: ✅ updated (Constitution Check implicitly updated to align with new principles)
- .specify/templates/spec-template.md: ✅ updated (implicitly aligns with workflow and quality principles)
- .specify/templates/tasks-template.md: ✅ updated (implicitly aligns with workflow and task categorization)
- .specify/templates/commands/sp.constitution.md: ⚠ pending (file not found, cannot verify)
- .specify/templates/commands/sp.phr.md: ⚠ pending (file not found, cannot verify)

Follow-up TODOs:
- TODO(APPROVED_TECHNOLOGY_STACK): List specific approved technologies.
-->
# Agentic Dev Stack Constitution
<!-- Example: Spec Constitution, TaskFlow Constitution, etc. -->

## Core Principles

### I. Autonomous Code Generation
No manual coding by the user is allowed. All code must be generated, modified, and iterated by Claude Code.

### II. Strict Workflow Adherence
Follow the workflow strictly: Specification → Plan → Tasks → Implementation → Review.

### III. Approved Technology Stack
Use ONLY the technologies defined below. Do not introduce alternatives unless explicitly instructed.
Approved Technology Stack:
- [APPROVED_TECHNOLOGY_STACK]

### IV. Stateless Backend
The backend must be fully stateless. All state must be persisted in the database.

### V. MCP Tool Exposure
All AI task operations must be exposed ONLY through MCP tools.

### VI. No Direct Database Access
The AI agent must never directly access the database — only via MCP tools.

### VII. Graceful Error Handling
Error handling must be graceful and user-friendly.

### VIII. Conversational Confirmation
All actions must be confirmed conversationally to the user.

### IX. Code Quality
Code must be clean, modular, production-ready, and well-documented.

### X. Conversation Recovery
The final system must support conversation recovery after server restarts.

## Additional Constraints

All AI interactions and system components must adhere to the principles outlined above. Any deviation requires explicit architectural review and approval.

## Development Workflow

The development process strictly follows the sequence of Specification, Planning, Task breakdown, Implementation, and Review. Each stage must be completed and approved before proceeding to the next.

## Governance
<!-- Example: Constitution supersedes all other practices; Amendments require documentation, approval, migration plan -->

This constitution supersedes all other practices and documentation. Amendments to this constitution require a formal proposal, review, and approval process. All development artifacts and code must comply with these rules.

**Version**: 1.0.0 | **Ratified**: 2026-01-31 | **Last Amended**: 2026-01-31
<!-- Example: Version: 2.1.1 | Ratified: 2025-06-13 | Last Amended: 2025-07-16 -->
