"""Database connection module for Todo backend."""

import os
from sqlalchemy.ext.asyncio import create_async_engine, AsyncEngine
from sqlmodel import SQLModel

# Get database URL from environment
_DATABASE_URL = os.getenv("DATABASE_URL", "")

# Convert postgres:// to postgresql+asyncpg:// for async driver
if _DATABASE_URL.startswith("postgres://"):
    ASYNC_DATABASE_URL = _DATABASE_URL.replace("postgres://", "postgresql+asyncpg://", 1)
elif _DATABASE_URL.startswith("postgresql://"):
    ASYNC_DATABASE_URL = _DATABASE_URL.replace("postgresql://", "postgresql+asyncpg://", 1)
else:
    ASYNC_DATABASE_URL = _DATABASE_URL

# Create async engine with connection pooling for Neon PostgreSQL
engine: AsyncEngine = create_async_engine(
    ASYNC_DATABASE_URL,
    echo=os.getenv("DEBUG", "false").lower() == "true",
    pool_pre_ping=True,  # Handle connection drops from serverless
    pool_size=5,
    max_overflow=10,
    pool_timeout=30,
) if ASYNC_DATABASE_URL else None


async def init_db() -> None:
    """Initialize database tables.

    Creates all SQLModel tables if they don't exist.
    For production, use Alembic migrations instead.
    """
    if engine is None:
        raise RuntimeError("DATABASE_URL environment variable not set")

    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)


async def close_db() -> None:
    """Close database connection pool."""
    if engine is not None:
        await engine.dispose()


__all__ = ["engine", "init_db", "close_db", "ASYNC_DATABASE_URL"]
