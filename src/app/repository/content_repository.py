from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from src.infrastructure.databases.database import get_session
from src.app.model.content import Content

class ContentRepository:

    async def get_all(self):
        async with get_session() as session:
            query = select(Content)
            result = await session.execute(query)
            return result.scalars().all()
    
    async def create(self, data):
        async with get_session() as session:
            content = Content(**data.model_dump())
            session.add(content)

            await session.commit()
            await session.refresh(content)

            return content
    
    async def updateOneField(self, id, field, value):
        async with get_session() as session:
            query = select(Content).where(Content.id == id)
            result = await session.execute(query)
            content = result.scalar_one_or_none()

            if not content:
                return None

            setattr(content, field, value)

            session.add(content)
            await session.commit()
            await session.refresh(content)
            return content

    async def update(self, id, data):
        async with get_session() as session:
            query = select(Content).where(Content.id == id)
            result = await session.execute(query)
            content = result.scalar_one_or_none()

            if not content:
                return None

            for key, value in data.model_dump(exclude_unset=True).items():
                setattr(content, key, value)

            session.add(content)
            await session.commit()
            await session.refresh(content)
            return content
    
    async def find(self, id):
        async with get_session() as session:
            query = select(Content).where(Content.id == id)
            result = await session.execute(query)
            return result.scalar_one_or_none()