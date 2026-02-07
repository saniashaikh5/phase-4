from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.services.db import create_db_and_tables
from src.api import tasks, chat # Import the tasks and chat routers


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Code to run on startup
    print("Creating database and tables...")
    create_db_and_tables()
    yield
    # Code to run on shutdown
    print("Shutting down...")


app = FastAPI(
    lifespan=lifespan,
    title="Task Management API",
    description="A modern API for managing tasks and to-do items.",
    version="0.1.0",
)


@app.get("/")
def read_root():
    """A simple health check endpoint."""
    return {"status": "ok"}


# Later, we will include routers from the /api directory
# from src.api import users
app.include_router(tasks.router, prefix="/api")
app.include_router(chat.router, prefix="/api")
# app.include_router(users.router, prefix="/api")
