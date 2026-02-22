from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import AsyncSession
from core.database import AsyncSessionLocal as Session


async def get_session() -> AsyncGenerator[AsyncSession, None]:
    """
    Fornece uma sessão assíncrona do SQLAlchemy.
    Uso típico: dependência do FastAPI.
    """
    async with Session() as session:
        yield session
