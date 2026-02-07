import pytest
from unittest.mock import MagicMock, patch
from sqlmodel import Session
from src.mcp_tools import add_task, list_tasks, complete_task
from src.models.task import Task
from src.models.user import User

@pytest.fixture
def mock_user():
    """Fixture for a mock user."""
    return User(id=1, username="testuser", email="test@example.com", hashed_password="hashedpassword")

@pytest.fixture
def mock_session():
    """Fixture for a mock database session."""
    session = MagicMock(spec=Session)
    
    # Mock the `exec` method to return a MagicMock that can have `first` and `all` methods
    exec_mock = MagicMock()
    session.exec.return_value = exec_mock
    
    return session

@patch('src.mcp_tools.get_session')
def test_add_task(mock_get_session, mock_user, mock_session):
    """Test adding a new task."""
    mock_get_session.return_value.__enter__.return_value = mock_session
    
    result = add_task("Test this new task", mock_user)
    
    mock_session.add.assert_called_once()
    mock_session.commit.assert_called_once()
    mock_session.refresh.assert_called_once()
    
    added_task = mock_session.add.call_args[0][0]
    assert isinstance(added_task, Task)
    assert added_task.title == "Test this new task"
    assert added_task.user_id == mock_user.id
    
    assert "Task added" in result

@patch('src.mcp_tools.get_session')
def test_list_tasks_with_tasks(mock_get_session, mock_user, mock_session):
    """Test listing tasks when tasks exist."""
    tasks = [
        Task(id=1, title="Task 1", completed=False, user_id=mock_user.id),
        Task(id=2, title="Task 2", completed=True, user_id=mock_user.id),
    ]
    mock_session.exec.return_value.all.return_value = tasks
    mock_get_session.return_value.__enter__.return_value = mock_session

    result = list_tasks(mock_user)

    assert "Your tasks" in result
    assert "Task 1 (Pending)" in result
    assert "Task 2 (Completed)" in result

@patch('src.mcp_tools.get_session')
def test_list_tasks_no_tasks(mock_get_session, mock_user, mock_session):
    """Test listing tasks when no tasks exist."""
    mock_session.exec.return_value.all.return_value = []
    mock_get_session.return_value.__enter__.return_value = mock_session

    result = list_tasks(mock_user)

    assert result == "You have no tasks."

@patch('src.mcp_tools.get_session')
def test_complete_task_success(mock_get_session, mock_user, mock_session):
    """Test completing a task successfully."""
    task = Task(id=1, title="Task to complete", completed=False, user_id=mock_user.id)
    mock_session.exec.return_value.first.return_value = task
    mock_get_session.return_value.__enter__.return_value = mock_session

    result = complete_task("Task to complete", mock_user)

    assert task.completed is True
    mock_session.add.assert_called_with(task)
    mock_session.commit.assert_called_once()
    mock_session.refresh.assert_called_with(task)
    assert "marked as complete" in result

@patch('src.mcp_tools.get_session')
def test_complete_task_not_found(mock_get_session, mock_user, mock_session):
    """Test completing a task that does not exist."""
    mock_session.exec.return_value.first.return_value = None
    mock_get_session.return_value.__enter__.return_value = mock_session

    result = complete_task("Non-existent task", mock_user)

    assert "not found" in result
    mock_session.add.assert_not_called()

@patch('src.mcp_tools.get_session')
def test_complete_task_already_completed(mock_get_session, mock_user, mock_session):
    """Test completing a task that is already complete."""
    task = Task(id=1, title="Already done", completed=True, user_id=mock_user.id)
    mock_session.exec.return_value.first.return_value = task
    mock_get_session.return_value.__enter__.return_value = mock_session

    result = complete_task("Already done", mock_user)

    assert "already marked as complete" in result
    mock_session.add.assert_not_called()
