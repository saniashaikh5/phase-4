from fastapi import APIRouter, Depends
from pydantic import BaseModel
from src.models import User
from src.services.auth import get_current_user
from src import mcp_tools
from sqlmodel import Session # Add this import
from src.services.db import get_session # Add this import


router = APIRouter(
    prefix="/chat",
    tags=["chat"],
    responses={404: {"description": "Not found"}},
)

class ChatMessage(BaseModel):
    message: str

@router.post("/")
def chat_handler(
    chat_message: ChatMessage,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session), # Add this dependency
):
    """
    Handles chat messages and routes them to the appropriate tool.
    Supports adding, listing, and completing tasks.
    """
    user_message = chat_message.message.lower()
    original_message = chat_message.message

    # Intent detection (more robust)
    if user_message.startswith("add task"):
        task_description = original_message[len("add task"):].strip()
        if task_description:
            return {"response": mcp_tools.add_task(task_description, current_user, session)}
        else:
            return {"response": "What task would you like to add?"}
    elif user_message.startswith("add"):
        task_description = original_message[len("add"):].strip()
        if task_description:
            return {"response": mcp_tools.add_task(task_description, current_user, session)}
        else:
            return {"response": "What task would you like to add?"}

    if user_message.startswith("complete"):
        task_title = original_message[len("complete"):].strip()
        if task_title:
            return {"response": mcp_tools.complete_task(task_title, current_user, session)}
        else:
            return {"response": "What task would you like to mark as complete?"}
    elif user_message.startswith("done"):
        task_title = original_message[len("done"):].strip()
        if task_title:
            return {"response": mcp_tools.complete_task(task_title, current_user, session)}
        else:
            return {"response": "What task would you like to mark as complete?"}
    
    if "list" in user_message or "show" in user_message or "tasks" in user_message:
        return {"response": mcp_tools.list_tasks(current_user, session)} # Pass session

    return {"response": "I can help you add, list, or complete tasks. What would you like to do?"}