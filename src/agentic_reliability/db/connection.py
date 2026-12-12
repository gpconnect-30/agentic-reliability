"""Database engine creation."""

from sqlalchemy import Engine, create_engine


def create_database_engine(database_url: str) -> Engine:
    """Create a synchronous SQLAlchemy engine with stale-connection checks."""
    return create_engine(database_url, pool_pre_ping=True)
