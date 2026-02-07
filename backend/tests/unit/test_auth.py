from datetime import timedelta, datetime, timezone

import pytest
from jose import jwt

from src.services.auth import (
    create_access_token,
    get_password_hash,
    verify_password,
    get_current_user,
    oauth2_scheme,
    TokenData
)
from fastapi import HTTPException, status
from unittest.mock import AsyncMock, patch, MagicMock
from sqlmodel import Session, select # Import Session and select


# Mock settings for testing purposes
class MockSettings:
    SECRET_KEY = "super-secret-test-key"
    ALGORITHM = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES = 1


mock_settings = MockSettings()

# Patch the settings import in auth.py
@pytest.fixture(autouse=True)
def mock_auth_settings():
    with patch('src.services.auth.settings', mock_settings):
        yield

# Fixture for a mock database session
@pytest.fixture
def mock_session():
    session = MagicMock(spec=Session)
    exec_mock = MagicMock()
    session.exec.return_value = exec_mock
    return session




def test_verify_password():
    hashed_password = get_password_hash("testpassword")
    assert verify_password("testpassword", hashed_password) is True
    assert verify_password("wrongpassword", hashed_password) is False


def test_get_password_hash():
    password = "testpassword"
    hashed_password = get_password_hash(password)
    assert hashed_password is not None
    assert isinstance(hashed_password, str)
    assert hashed_password != password


def test_create_access_token():
    data = {"sub": "testuser"}
    token = create_access_token(data)
    assert token is not None
    assert isinstance(token, str)

    # Decode to verify
    decoded_payload = jwt.decode(token, mock_settings.SECRET_KEY, algorithms=[mock_settings.ALGORITHM])
    assert decoded_payload["sub"] == "testuser"
    assert "exp" in decoded_payload


def test_create_access_token_with_expiry():
    data = {"sub": "testuser"}
    expires_delta = timedelta(minutes=5)
    token = create_access_token(data, expires_delta=expires_delta)

    decoded_payload = jwt.decode(token, mock_settings.SECRET_KEY, algorithms=[mock_settings.ALGORITHM])
    assert "exp" in decoded_payload
    # Check if expiration is roughly 5 minutes from now (allowing for slight time differences)
    expected_expire = datetime.now(timezone.utc) + expires_delta
    assert decoded_payload["exp"] == pytest.approx(int(expected_expire.timestamp()), abs=2)


@pytest.mark.asyncio
async def test_get_current_user_valid_token(mock_session): # Add mock_session here
    user_data = {"sub": "testuser"}
    token = create_access_token(user_data)
    
    # Mock the session to return a valid user
    mock_user_from_db = MagicMock()
    mock_user_from_db.username = "testuser"
    mock_session.exec.return_value.first.return_value = mock_user_from_db

    token_data = await get_current_user(token=token, session=mock_session) # Pass mock_session
    assert token_data.username == "testuser"


@pytest.mark.asyncio
async def test_get_current_user_invalid_token(mock_session): # Add mock_session here
    with pytest.raises(HTTPException) as exc_info:
        await get_current_user(token="invalid_token", session=mock_session) # Pass mock_session
    assert exc_info.value.status_code == status.HTTP_401_UNAUTHORIZED
    assert exc_info.value.detail == "Could not validate credentials"


@pytest.mark.asyncio
async def test_get_current_user_expired_token(mock_session): # Add mock_session here
    user_data = {"sub": "testuser"}
    # Create a token that expires very quickly
    expired_token = create_access_token(user_data, expires_delta=timedelta(seconds=-1))

    with pytest.raises(HTTPException) as exc_info:
        await get_current_user(token=expired_token, session=mock_session) # Pass mock_session
    assert exc_info.value.status_code == status.HTTP_401_UNAUTHORIZED
    assert exc_info.value.detail == "Could not validate credentials"


@pytest.mark.asyncio
async def test_get_current_user_no_username_in_token(mock_session): # Add mock_session here
    # Create a token without a 'sub' claim (which is used for username)
    token_without_sub = create_access_token({})

    with pytest.raises(HTTPException) as exc_info:
        await get_current_user(token=token_without_sub, session=mock_session) # Pass mock_session
    assert exc_info.value.status_code == status.HTTP_401_UNAUTHORIZED
    assert exc_info.value.detail == "Could not validate credentials"

# Add a test for user not found in DB
@pytest.mark.asyncio
async def test_get_current_user_not_found_in_db(mock_session):
    user_data = {"sub": "nonexistentuser"}
    token = create_access_token(user_data)

    mock_session.exec.return_value.first.return_value = None # User not found

    with pytest.raises(HTTPException) as exc_info:
        await get_current_user(token=token, session=mock_session)
    assert exc_info.value.status_code == status.HTTP_401_UNAUTHORIZED
    assert exc_info.value.detail == "Could not validate credentials"