# app/models/user.py

from datetime import datetime
from sqlalchemy import String, Integer, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column
from app.database import Base

class User(Base):
    """
    Minimal User model expected by tests:

    - id (PK, int)
    - username (unique)
    - email (unique)
    - password_hash (hashed password string)
    - created_at (timestamp, defaults to now)

    Note: This intentionally omits JWT helpers and additional fields
    so that `from app.models import User` works cleanly with the tests.
    """
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    username: Mapped[str] = mapped_column(String(50), unique=True, nullable=False, index=True)
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False, index=True)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    created_at: Mapped[datetime] = mapped_column(
        DateTime, server_default=func.now(), nullable=False
    )

    def __repr__(self) -> str:
        return f"<User username={self.username!r} email={self.email!r}>"
