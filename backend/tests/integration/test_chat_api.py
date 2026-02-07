import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine, select

from src.main import app
from src.services.db import get_session
from src.models import User, Task
from src.services.auth import get_password_hash, create_access_token
from datetime import timedelta


# Setup a test database engine
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, echo=False)


# Override the get_session dependency to use the test database
@pytest.fixture(name="session")
def session_fixture():
    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        yield session
    SQLModel.metadata.drop_all(engine)


@pytest.fixture(name="client")
def client_fixture(session: Session):
    def get_session_override():
        yield session

    app.dependency_overrides[get_session] = get_session_override
    client = TestClient(app)
    yield client
    app.dependency_overrides.clear()


@pytest.fixture(name="test_user")
def test_user_fixture(session: Session):
    user = User(username="testuser", hashed_password=get_password_hash("testpassword"))
    session.add(user)
    session.commit()
    session.refresh(user)
    return user


@pytest.fixture(name="auth_token")
def auth_token_fixture(test_user: User):
    # Mock settings for testing purposes
    class MockSettings:
        SECRET_KEY = "super-secret-test-key"
        ALGORITHM = "HS256"
        ACCESS_TOKEN_EXPIRE_MINUTES = 1

    mock_settings = MockSettings()

    return create_access_token(
        data={"sub": test_user.username},
        expires_delta=timedelta(minutes=mock_settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    )


def test_chat_add_task(client: TestClient, auth_token: str, test_user: User, session: Session):
    headers = {"Authorization": f"Bearer {auth_token}"}
    response = client.post(
        "/api/chat/",
        json={"message": "add task Buy groceries"},
        headers=headers,
    )
    assert response.status_code == 200
    assert response.json()["response"] == "Task added: Buy groceries"

    # Verify task is in the database
    task = session.exec(select(Task).where(Task.user_id == test_user.id, Task.title == "Buy groceries")).first()
    assert task is not None
    assert task.title == "Buy groceries"
    assert task.completed is False


def test_chat_list_tasks(client: TestClient, auth_token: str, test_user: User, session: Session):
    # Add a few tasks first
    task1 = Task(title="Task 1", user_id=test_user.id)
    task2 = Task(title="Task 2", user_id=test_user.id)
    session.add(task1)
    session.add(task2)
    session.commit()
    session.refresh(task1)
    session.refresh(task2)

    headers = {"Authorization": f"Bearer {auth_token}"}
    response = client.post(
        "/api/chat/",
        json={"message": "list tasks"},
        headers=headers,
    )
    assert response.status_code == 200
    expected_response = (
        f"Your tasks:\n"
        f"- {task1.title} (Pending)\n"
        f"- {task2.title} (Pending)\n"
    )
    assert response.json()["response"] == expected_response


def test_chat_list_tasks_no_tasks(client: TestClient, auth_token: str):
    headers = {"Authorization": f"Bearer {auth_token}"}
    response = client.post(
        "/api/chat/",
        json={"message": "list tasks"},
        headers=headers,
    )
    assert response.status_code == 200
    assert response.json()["response"] == "You have no tasks."


def test_chat_complete_task(client: TestClient, auth_token: str, test_user: User, session: Session):
    # Add a task to complete
    task = Task(title="Task to complete", user_id=test_user.id)
    session.add(task)
    session.commit()
    session.refresh(task)

    headers = {"Authorization": f"Bearer {auth_token}"}
    response = client.post(
        "/api/chat/",
        json={"message": "complete Task to complete"},
        headers=headers,
    )
    assert response.status_code == 200
    assert response.json()["response"] == "Task 'Task to complete' marked as complete."

    # Verify task status in database
    completed_task = session.exec(select(Task).where(Task.id == task.id)).first()
    assert completed_task is not None
    assert completed_task.completed is True


def test_chat_complete_task_not_found(client: TestClient, auth_token: str):
    headers = {"Authorization": f"Bearer {auth_token}"}
    response = client.post(
        "/api/chat/",
        json={"message": "complete Non-existent task"},
        headers=headers,
    )
    assert response.status_code == 200
    assert response.json()["response"] == "Task 'Non-existent task' not found."


def test_chat_unauthorized(client: TestClient):
    response = client.post(
        "/api/chat/",
        json={"message": "add task Unauthorized task"},
    )
    assert response.status_code == 401
    assert "Not authenticated" in response.json()["detail"]