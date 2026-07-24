import asyncio

from sqlalchemy import text

from backend.database.session import engine


async def test_connection():
    async with engine.connect() as conn:
        result = await conn.execute(text("SELECT version();"))
        print(result.scalar())


if __name__ == "__main__":
    asyncio.run(test_connection())