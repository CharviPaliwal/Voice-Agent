"""Create the Call Intelligence table without touching existing tables.

Run manually with: ``python -m backend.database.migrations.add_call_reports``
"""

import asyncio

from backend.database.call_reports_schema import ensure_call_reports_table


async def upgrade() -> None:
    await ensure_call_reports_table()


if __name__ == "__main__":
    asyncio.run(upgrade())
