import os
import pytest
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from app.db import Base
from app.models import User
from app.security import hash_password

TEST_DB_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@db:5432/fastapi_db")

@pytest.fixture(scope="module")
def db():
    engine = create_engine(TEST_DB_URL, pool_pre_ping=True)
    TestingSession = sessionmaker(bind=engine, autoflush=False, autocommit=False)
    # fresh tables in a test schema context
    Base.metadata.create_all(bind=engine)
    try:
        yield TestingSession()
    finally:
        # clean up users table
        with engine.begin() as conn:
            conn.execute(text("TRUNCATE TABLE users RESTART IDENTITY CASCADE;"))

def test_user_uniqueness(db):
    u1 = User(username="alice", email="alice@example.com", password_hash=hash_password("password123"))
    db.add(u1)
    db.commit()

    # same username -> should fail at commit due to unique index
    u2 = User(username="alice", email="alice2@example.com", password_hash=hash_password("password123"))
    db.add(u2)
    with pytest.raises(Exception):
        db.commit()
        db.rollback()

def test_basic_insert_and_read(db):
    u = User(username="bob", email="bob@example.com", password_hash=hash_password("password123"))
    db.add(u)
    db.commit()
    db.refresh(u)

    got = db.get(User, u.id)
    assert got is not None
    assert got.username == "bob"
