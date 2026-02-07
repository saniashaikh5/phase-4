# Todo AI Chatbot

This project implements a Todo AI Chatbot with a FastAPI backend and a React frontend. Users can interact with the bot using natural language commands to add, list, and complete tasks.

## Features

-   **Natural Language Task Management**: Add, list, and complete tasks through a chat interface.
-   **User Authentication**: Secure API endpoints with JWT-based authentication.
-   **Database Persistence**: Store tasks, conversations, and user data using SQLModel and PostgreSQL (via Alembic migrations).
-   **Modular Backend**: Organized into API endpoints, MCP tools, and services.
-   **Responsive Frontend**: React application for a user-friendly chat experience.

## Setup Instructions

### Prerequisites

Before you begin, ensure you have the following installed:

-   **Python 3.10+**: [Download Python](https://www.python.org/downloads/)
-   **Poetry**: Python package manager. Install with `pip install poetry` or follow the [Poetry documentation](https://python-poetry.org/docs/#installation).
-   **Node.js & npm/yarn**: [Download Node.js](https://nodejs.org/en/download/) (npm is included) or [install Yarn](https://classic.yarnpkg.com/en/docs/install).
-   **PostgreSQL**: A running PostgreSQL database instance. You can use a local installation or a cloud service like Neon.

### Backend Setup

1.  **Navigate to the backend directory**:
    ```bash
    cd backend
    ```

2.  **Install Python dependencies**:
    ```bash
    poetry install --no-root
    ```

3.  **Configure Environment Variables**:
    Create a `.env` file in the `backend/` directory with your database URL, JWT secret key, and Gemini API Key:
    ```
    DATABASE_URL="postgresql://user:password@host:port/dbname"
    SECRET_KEY="your-super-secret-jwt-key"
    ALGORITHM="HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES=30
    GEMINI_API_KEY="VKm1aZgajHZXcHLflxQvb23rB9vQybF6DDsKDPNa"
    ```
    *Replace `user`, `password`, `host`, `port`, `dbname` with your PostgreSQL credentials.*
    *Generate a strong `SECRET_KEY`.*

4.  **Run Database Migrations**:
    ```bash
    poetry run alembic upgrade head
    ```
    This will create the necessary tables in your PostgreSQL database.

### Frontend Setup

1.  **Navigate to the frontend directory**:
    ```bash
    cd frontend
    ```

2.  **Install Node.js dependencies**:
    ```bash
    npm install
    # or
    yarn install
    ```

## Running the Application

### Backend

1.  **Navigate to the backend directory**:
    ```bash
    cd backend
    ```

2.  **Start the FastAPI server**:
    ```bash
    poetry run uvicorn src.main:app --reload
    ```
    The backend API will be available at `http://127.0.0.1:8000`.

### Frontend

1.  **Navigate to the frontend directory**:
    ```bash
    cd frontend
    ```

2.  **Start the React development server**:
    ```bash
    npm run dev
    # or
    yarn dev
    ```
    The frontend application will typically open in your browser at `http://localhost:5173` (or another available port).

## Usage Instructions

1.  **Register/Login**: Open the frontend application in your browser. Register a new user or log in with existing credentials.
2.  **Chat Interface**: Once logged in, you will see a chat interface. Type your commands in natural language.

### Example Commands:

-   **Add a task**: "add task Buy groceries"
-   **List tasks**: "list tasks"
-   **Complete a task**: "complete Buy groceries"

The bot will respond with the results of your commands.