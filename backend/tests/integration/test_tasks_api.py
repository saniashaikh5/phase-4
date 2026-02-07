import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine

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
        return session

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


def test_create_task(client: TestClient, auth_token: str):
    headers = {"Authorization": f"Bearer {auth_token}"}
    response = client.post(
        "/api/tasks/",
        json={"title": "Test Task", "description": "This is a test task."},
        headers=headers,
    )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Task"
    assert data["description"] == "This is a test task."
    assert "id" in data
    assert "user_id" in data
    assert data["completed"] is False


def test_create_task_unauthorized(client: TestClient):
    response = client.post(
        "/api/tasks/",
        json={"title": "Test Task", "description": "This is a test task."},
    )
    assert response.status_code == 401


def test_get_all_tasks(client: TestClient, auth_token: str, test_user: User, session: Session):
    # Create some tasks for the test user
    task1 = Task(title="Task 1", user_id=test_user.id)
    task2 = Task(title="Task 2", user_id=test_user.id)
    session.add(task1)
    session.add(task2)
    session.commit()
    session.refresh(task1)
    session.refresh(task2)

    headers = {"Authorization": f"Bearer {auth_token}"}
    response = client.get("/api/tasks/", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["title"] == "Task 1"
    assert data[1]["title"] == "Task 2"


def test_get_all_tasks_no_tasks(client: TestClient, auth_token: str):
    headers = {"Authorization": f"Bearer {auth_token}"}
    response = client.get("/api/tasks/", headers=headers)
    assert response.status_code == 200
    assert len(response.json()) == 0


def test_get_task_by_id(client: TestClient, auth_token: str, test_user: User, session: Session):
    task = Task(title="Single Task", description="Description", user_id=test_user.id)
    session.add(task)
    session.commit()
    session.refresh(task)

    headers = {"Authorization": f"Bearer {auth_token}"}
    response = client.get(f"/api/tasks/{task.id}", headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Single Task"
    assert data["id"] == task.id


def test_get_task_by_id_not_found(client: TestClient, auth_token: str):
    headers = {"Authorization": f"Bearer {auth_token}"}
    response = client.get("/api/tasks/999", headers=headers) # Non-existent ID
    assert response.status_code == 404
    assert "Task not found" in response.json()["detail"]


def test_get_task_by_id_not_owned(client: TestClient, auth_token: str, session: Session):
    # Create a task for a different user
    other_user = User(username="otheruser", hashed_password=get_password_hash("otherpassword"))
    session.add(other_user)
    session.commit()
    session.refresh(other_user)

    task = Task(title="Other User's Task", user_id=other_user.id)
    session.add(task)
    session.commit()
    session.refresh(task)

    headers = {"Authorization": f"Bearer {auth_token}"}
    response = client.get(f"/api/tasks/{task.id}", headers=headers)
    assert response.status_code == 404
    assert "Task not found" in response.json()["detail"]


def test_update_task(client: TestClient, auth_token: str, test_user: User, session: Session):
    task = Task(title="Original Title", description="Original Desc", user_id=test_user.id)
    session.add(task)
    session.commit()
    session.refresh(task)

    headers = {"Authorization": f"Bearer {auth_token}"}
    updated_data = {"title": "Updated Title", "description": "Updated Desc", "completed": True}
    response = client.put(f"/api/tasks/{task.id}", json=updated_data, headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Title"
    assert data["description"] == "Updated Desc"
    assert data["completed"] is True
    assert data["id"] == task.id


def test_update_task_not_found(client: TestClient, auth_token: str):
    headers = {"Authorization": f"Bearer {auth_token}"}
    updated_data = {"title": "Updated Title", "description": "Updated Desc", "completed": True}
    response = client.put("/api/tasks/999", json=updated_data, headers=headers)
    assert response.status_code == 404
    assert "Task not found" in response.json()["detail"]


def test_update_task_not_owned(client: TestClient, auth_token: str, session: Session):
    other_user = User(username="otheruser_update", hashed_password=get_password_hash("otherpassword_update"))
    session.add(other_user)
    session.commit()
    session.refresh(other_user)

    task = Task(title="Other User's Task", user_id=other_user.id)
    session.add(task)
    session.commit()
    session.refresh(task)

    headers = {"Authorization": f"Bearer {auth_token}"}
    updated_data = {"title": "Attempted Update", "description": "Attempted update desc", "completed": True}
    response = client.put(f"/api/tasks/{task.id}", json=updated_data, headers=headers)
    assert response.status_code == 404
    assert "Task not found" in response.json()["detail"]


def test_delete_task(client: TestClient, auth_token: str, test_user: User, session: Session):
    task = Task(title="Task to Delete", user_id=test_user.id)
    session.add(task)
    session.commit()
    session.refresh(task)

    headers = {"Authorization": f"Bearer {auth_token}"}
    response = client.delete(f"/api/tasks/{task.id}", headers=headers)
    assert response.status_code == 204 # No content response for successful deletion

    # Verify task is deleted from the database
    deleted_task = session.get(Task, task.id)
    assert deleted_task is None


def test_delete_task_not_found(client: TestClient, auth_token: str):
    headers = {"Authorization": f"Bearer {auth_token}"}
    response = client.delete("/api/tasks/999", headers=headers)
    assert response.status_code == 404
    assert "Task not found" in response.json()["detail"]


def test_delete_task_not_owned(client: TestClient, auth_token: str, session: Session):
    other_user = User(username="otheruser_delete", hashed_password=get_password_hash("otherpassword_delete"))
    session.add(other_user)
    session.commit()
    session.refresh(other_user)

    task = Task(title="Other User's Task to Delete", user_id=other_user.id)
    session.add(task)
    session.commit()
    session.refresh(task)

    headers = {"Authorization": f"Bearer {auth_token}"}
    response = client.delete(f"/api/tasks/{task.id}", headers=headers)
    assert response.status_code == 404
    assert "Task not found" in response.json()["detail"]