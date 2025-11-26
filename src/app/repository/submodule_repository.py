from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from src.infrastructure.databases.database import get_session
from src.app.model.submodule import Submodule

class SubmoduleRepository:

    async def get_all(self):
        async with get_session() as session:
            query = select(Submodule)
            result = await session.execute(query)
            return result.scalars().all()

    async def get_by_id(self, submodule_id: int):
        async with get_session() as session:
            query = select(Submodule).where(Submodule.id == submodule_id)
            result = await session.execute(query)
            return result.scalar_one_or_none()

    async def create(self, data):
        async with get_session() as session:
            submodule = Submodule(**data.model_dump())

            session.add(submodule)
            await session.commit()
            await session.refresh(submodule)

            return submodule

    async def update(self, submodule_id: int, data):
        async with get_session() as session:
            submodule = await session.get(Submodule, submodule_id)
            if not submodule:
                return None
            
            payload = data.model_dump(exclude_unset=True)
            for key, value in payload.items():
                setattr(submodule, key, value)

            await session.commit()
            await session.refresh(submodule)

            return submodule

    async def delete(self, submodule_id: int):
        async with get_session() as session:
            submodule = await session.get(Submodule, submodule_id)
            if not submodule:
                return False

            await session.delete(submodule)
            await session.commit()
            return True
