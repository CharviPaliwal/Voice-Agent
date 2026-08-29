from backend.database.base import Base
from backend.database.session import engine

from backend.models.lead import Lead
from backend.models.call_session import CallSession
from backend.models.conversation import ConversationMessage
from backend.models.lead_insights import LeadInsights
from backend.models.call_report import CallReport
from backend.models.call_report import CallReport
import asyncio


async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


if __name__ == "__main__":
    asyncio.run(init_db())
