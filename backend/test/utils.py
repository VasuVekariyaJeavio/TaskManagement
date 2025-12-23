from sqlalchemy import create_engine, text
from sqlalchemy.pool import StaticPool
from sqlalchemy.orm import sessionmaker
from fastapi.testclient import TestClient
import pytest

from backend.database import Base
from backend.main import app
from backend.database import get_db
from backend.routes.auth import get_current_user, bcrypt_context
from backend.models import Users, Tasks


SQLALCHEMY_DATABASE_URL = "sqlite:///./testdb.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base.metadata.create_all(bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

def override_get_current_user():
    return {
        "email": "testuser@example.com",
        "id": 1
    }

app.dependency_overrides[get_db] = override_get_db
app.dependency_overrides[get_current_user] = override_get_current_user

client = TestClient(app)



@pytest.fixture
def test_user():
    user = Users(
        email="testuser@example.com",
        hashed_password=bcrypt_context.hash("testpassword"),
        is_active=True
    )

    db = TestingSessionLocal()
    db.add(user)
    db.commit()
    db.refresh(user)

    yield user

    with engine.connect() as connection:
        connection.execute(text("DELETE FROM users;"))
        connection.commit()


@pytest.fixture
def test_task(test_user):
    task = Tasks(
        title="Test Task",
        description="Testing task creation",
        priority=3,
        complete=False,
        owner_id=test_user.id
    )

    db = TestingSessionLocal()
    db.add(task)
    db.commit()
    db.refresh(task)

    yield task

    with engine.connect() as connection:
        connection.execute(text("DELETE FROM todos;"))
        connection.commit()
