from sqlalchemy.ext.asyncio import AsyncSession

from backend.models.conversation import ConversationMessage


async def save_message(
    db: AsyncSession,
    call_session_id,
    speaker: str,
    message: str,
):
    conversation = ConversationMessage(
        call_session_id=call_session_id,
        speaker=speaker,
        message=message,
    )

    db.add(conversation)

    await db.commit()
    await db.refresh(conversation)

    return conversation