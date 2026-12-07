from collections.abc import AsyncGenerator
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from app.core.config import settings

# Асинхронный движок. echo=False - чтобы не спамить в консоль SQL-запросами
# Если нужно дебажить, ставим echo=True

engine = create_async_engine(settings.database_url, echo=False)
AsyncSessionLocal = async_sessionmaker(engine, expire_on_commit=False)

# Генератор сессий
# Создает сессию на время одного HTTP-запроса и закрывает после

async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionLocal() as session:
        yield session