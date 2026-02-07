from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select

from src.models import Task, User
from src.services.auth import get_current_user
from src.services.db import get_session


router = APIRouter(
    prefix="/tasks",
    tags=["tasks"],
    responses={404: {"description": "Not found"}},
)



@router.post("/", response_model=Task, status_code=status.HTTP_201_CREATED)
def create_task(
    task: Task,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session),
):
    """
    Create a new task for the current user.
    """
    task.user_id = current_user.id
    session.add(task)
    session.commit()
    session.refresh(task)
    return task



@router.get("/", response_model=List[Task])
def get_all_tasks(
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session),
):
    """
    Retrieve all tasks for the current user.
    """
    tasks = session.exec(select(Task).where(Task.user_id == current_user.id)).all()
    return tasks



@router.get("/{task_id}", response_model=Task)
def get_task_by_id(
    task_id: int,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session),
):
    """
    Retrieve a specific task by ID for the current user.
    """
    task = session.exec(
        select(Task)
        .where(Task.id == task_id, Task.user_id == current_user.id)
    ).first()
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found or you don't have permission to access it."
        )
    return task



@router.put("/{task_id}", response_model=Task)
def update_task(
    task_id: int,
    task_update: Task, # Assuming Task for update for simplicity, could be a dedicated TaskUpdate model
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session),
):
    """
    Update an existing task for the current user.
    """
    task = session.exec(
        select(Task)
        .where(Task.id == task_id, Task.user_id == current_user.id)
    ).first()
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found or you don't have permission to access it."
        )
    
    # Update task attributes
    task.title = task_update.title
    task.description = task_update.description
    task.completed = task_update.completed
    
    session.add(task)
    session.commit()
    session.refresh(task)
    return task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(
    task_id: int,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_session),
):
    """
    Delete a task for the current user.
    """
    task = session.exec(
        select(Task)
        .where(Task.id == task_id, Task.user_id == current_user.id)
    ).first()
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found or you don't have permission to access it."
        )
    
    session.delete(task)
    session.commit()
    return {"message": "Task deleted successfully"}