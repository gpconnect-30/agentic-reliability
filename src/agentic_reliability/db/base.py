"""SQLAlchemy metadata used by application-owned database models."""

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """Base class for application database models."""
