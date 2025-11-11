from sqlalchemy import Column, Integer, String, DateTime, func
from sqlalchemy.orm import validates
from .db import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    email = Column(String(100), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    @validates("username", "email")
    def strip_values(self, key, value):
        return value.strip() if isinstance(value, str) else value
