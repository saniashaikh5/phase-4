from sqlmodel import Session, SQLModel, create_engine

from src.config import settings

# The echo=True argument will make SQLModel print all the SQL statements it executes, which is useful for debugging.
engine = create_engine(settings.DATABASE_URL, echo=True)


def create_db_and_tables():
    """
    Initializes the database and creates all tables defined by SQLModel models.
    This function should be called once on application startup.
    """
    # This is where you would import your models so that SQLModel knows about them.
    from src.models import Task, User, Conversation, Message
    SQLModel.metadata.create_all(engine)


def get_session():
    """
    FastAPI dependency that provides a database session for each request.
    It ensures that the session is properly closed after the request is finished.
    """
    with Session(engine) as session:
        yield session
