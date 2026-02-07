import os
import pytest
from dotenv import dotenv_values, find_dotenv
import sys
from unittest.mock import MagicMock # Import MagicMock

# Path to the .env file in the backend directory
dotenv_path = find_dotenv(filename="../.env")

# This code runs before any tests are collected
if dotenv_path:
    env_vars = dotenv_values(dotenv_path)
    for key, value in env_vars.items():
        os.environ[key] = value

# Set default values for missing variables to avoid validation errors if .env is incomplete during testing
os.environ.setdefault("DATABASE_URL", os.getenv("DATABASE_URL", "sqlite:///./test.db"))
os.environ.setdefault("SECRET_KEY", os.getenv("SECRET_KEY", "test-secret-key"))
os.environ.setdefault("ALGORITHM", os.getenv("ALGORITHM", "HS256"))
os.environ.setdefault("ACCESS_TOKEN_EXPIRE_MINUTES", os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "1"))
os.environ.setdefault("GEMINI_API_KEY", os.getenv("GEMINI_API_KEY", "test-api-key"))

# If src.config was already imported, delete it from sys.modules to force a reload
# so that the Settings() object is re-instantiated with the new environment variables.
if "src.config" in sys.modules:
    del sys.modules["src.config"]

# Now import Settings (which will also instantiate `settings = Settings()`)
from src.config import Settings
# Now import the actual settings object
from src.config import settings

@pytest.fixture(autouse=True, scope="session")
def load_settings_for_tests():
    """
    Ensures that the settings object is configured for tests.
    This fixture ensures that the necessary environment variables are set
    before src.config.settings is accessed by any test.
    """
    # The setup above handles setting os.environ.
    # The import of Settings and settings also ensures it's configured.
    pass

# Fixture to mock pwd_context
@pytest.fixture(autouse=True) # autouse=True ensures it applies to all tests
def mock_pwd_context(monkeypatch):
    def mock_hash_func(password):
        return f"{password}_hashed"

    def mock_verify_func(plain_password, hashed_password):
        return f"{plain_password}_hashed" == hashed_password

    mock_context = MagicMock()
    mock_context.hash.side_effect = mock_hash_func
    mock_context.verify.side_effect = mock_verify_func
    monkeypatch.setattr("src.services.auth.pwd_context", mock_context)