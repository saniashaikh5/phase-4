from sqlmodel import Session, select
from src.models import Task, User

def add_task(task_description: str, current_user: User, session: Session) -> str:
    """
    Adds a new task to the database for the current user.

    Args:
        task_description: The description of the task.
        current_user: The user object for the currently authenticated user.
        session: The database session.

    Returns:
        A confirmation message.
    """
    task = Task(title=task_description, user_id=current_user.id)
    session.add(task)
    session.commit()
    session.refresh(task)
    return f"Task added: {task.title}"

def list_tasks(current_user: User, session: Session) -> str:
    """
    Lists all tasks for the current user.

    Args:
        current_user: The user object for the currently authenticated user.
        session: The database session.

    Returns:
        A string containing the list of tasks, or a message if no tasks are found.
    """
    tasks = session.exec(select(Task).where(Task.user_id == current_user.id)).all()
    if not tasks:
        return "You have no tasks."
    
    task_list = "Your tasks:\n"
    for task in tasks:
        status = "Completed" if task.completed else "Pending"
        task_list += f"- {task.title} ({status})\n"
    return task_list

def complete_task(task_title: str, current_user: User, session: Session) -> str:
    """
    Marks a task as complete for the current user.

    Args:
        task_title: The title of the task to complete.
        current_user: The user object for the currently authenticated user.
        session: The database session.

    Returns:
        A confirmation message.
    """
    task = session.exec(
        select(Task).where(Task.title == task_title, Task.user_id == current_user.id)
    ).first()

    if not task:
        return f"Task '{task_title}' not found."

    if task.completed:
        return f"Task '{task_title}' is already marked as complete."

    task.completed = True
    session.add(task)
    session.commit()
    session.refresh(task)
    return f"Task '{task_title}' marked as complete."