import asyncio

from backend.database.init_db import init_db


asyncio.run(init_db())