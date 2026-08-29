from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.models.conversation import ConversationMessage


class TranscriptBuilder:

    @staticmethod
    async def build(
        db: AsyncSession,
        call_session_id: int,
    ) -> str:

        result = await db.execute(
            select(ConversationMessage)
            .where(
                ConversationMessage.call_session_id == call_session_id
            )
            .order_by(ConversationMessage.created_at)
        )

        messages = result.scalars().all()

        transcript = []

        for message in messages:
            speaker = (
                "Customer"
                if message.speaker == "customer"
                else "Batey"
            )

            transcript.append(
                f"{speaker}: {message.message}"
            )

        return "\n".join(transcript)
