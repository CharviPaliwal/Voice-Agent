from sqlalchemy.ext.asyncio import (
    create_async_engine,
    async_sessionmaker,
    AsyncSession,
)

from backend.config import DATABASE_URL

engine = create_async_engine(
    DATABASE_URL,
    # Avoid synchronous SQL logging work on every live voice turn. The engine
    # remains long-lived and performs a lightweight health check before reusing
    # a pooled connection.
    echo=False,
    pool_pre_ping=True,
    future=True,
)

AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


async def get_db():
    async with AsyncSessionLocal() as session:
        yield session
