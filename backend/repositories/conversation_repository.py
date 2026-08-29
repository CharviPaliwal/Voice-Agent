from sqlalchemy import select

from backend.models.conversation import ConversationMessage


class ConversationRepository:

    @staticmethod
    async def get_messages(
        db,
        call_session_id,
    ):

        result = await db.execute(

            select(ConversationMessage)

            .where(
                ConversationMessage.call_session_id
                == call_session_id
            )

            .order_by(
                ConversationMessage.created_at
            )

        )

        return result.scalars().all()