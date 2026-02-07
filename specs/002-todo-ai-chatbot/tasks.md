# Tasks for Todo AI Chatbot

**Feature**: `002-todo-ai-chatbot`
**Plan**: `specs/002-todo-ai-chatbot/plan.md`
**Created**: 2026-01-31

## Phase 1: Setup

- [X] T001 Create backend project structure with Poetry in `backend/`
- [X] T002 Create frontend project structure with Vite in `frontend/`

## Phase 2: Foundational

- [X] T003 [P] Define SQLModel models for Task, Conversation, Message in `backend/src/models.py`
- [X] T004 Set up Alembic for database migrations in `backend/`
- [X] T005 Generate initial migration script for the models using Alembic.
- [X] T006 [P] Implement authentication middleware in `backend/src/services/auth.py`

## Phase 3: User Story 1 - Add a task

**Goal**: As a user, I want to add a task to my todo list by typing a natural language command in the chat interface.
**Independent Test**: User can add a task and see a confirmation message. The task is persisted in the database.

- [X] T007 [US1] Implement the `add_task` MCP tool handler in `backend/src/mcp_tools.py`
- [X] T008 [US1] Implement the chat endpoint in `backend/src/main.py` to handle the `add_task` command.
- [X] T009 [US1] Implement the frontend logic in `frontend/src/App.jsx` to send a message to the backend.

## Phase 4: User Story 2 - List tasks

**Goal**: As a user, I want to list my tasks by typing a natural language command.
**Independent Test**: The user can ask to list tasks and see the list of their tasks.

- [X] T010 [US2] Implement the `list_tasks` MCP tool handler in `backend/src/mcp_tools.py`
- [X] T011 [US2] Update the chat endpoint in `backend/src/main.py` to handle the `list_tasks` command.
- [X] T012 [US2] Implement the frontend logic in `frontend/src/App.jsx` to display the list of tasks.

## Phase 5: User Story 3 - Complete a task

**Goal**: As a user, I want to mark a task as complete using natural language.
**Independent Test**: User can mark a task as complete and it is reflected in the database.

- [X] T013 [US3] Implement the `complete_task` MCP tool handler in `backend/src/mcp_tools.py`
- [X] T014 [US3] Update the chat endpoint in `backend/src/main.py` to handle the `complete_task` command.
- [X] T015 [US3] Update the frontend logic in `frontend/src/App.jsx` to reflect the completed status of a task.

## Phase 6: Polish & Cross-Cutting Concerns

- [X] T016 [P] Write unit tests for all MCP tool handlers in `backend/tests/unit/test_mcp_tools.py`
- [X] T017 [P] Write integration tests for the FastAPI chat endpoint in `backend/tests/integration/test_chat_api.py`
- [X] T018 Create a `README.md` with setup and usage instructions.

## Dependencies

- User Story 1 (Add a task) is the highest priority and should be implemented first.
- User Story 2 (List tasks) and User Story 3 (Complete a task) can be implemented in parallel after User Story 1 is complete.

## Parallel Execution

- Within each user story, the backend and frontend tasks can be worked on in parallel to some extent.
- The foundational tasks can be parallelized.

## Implementation Strategy

The implementation will follow an MVP-first approach, focusing on delivering User Story 1 as a complete, end-to-end slice of functionality. Subsequent user stories will be implemented incrementally.
