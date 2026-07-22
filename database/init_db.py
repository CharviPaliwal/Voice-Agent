from database.base import Base
from database.session import engine

from models.lead import Lead
from models.call_session import CallSession
from models.conversation import ConversationMessage

import asyncio


async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


if __name__ == "__main__":
    asyncio.run(init_db())