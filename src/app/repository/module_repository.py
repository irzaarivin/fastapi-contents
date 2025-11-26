from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from src.infrastructure.databases.database import get_session
from src.app.model.module import Module

class ModuleRepository:

    async def get_all(self):
        async with get_session() as session:
            query = select(Module)
            result = await session.execute(query)
            return result.scalars().all()

    async def get_by_id(self, module_id: int):
        async with get_session() as session:
            query = select(Module).where(Module.id == module_id)
            result = await session.execute(query)
            return result.scalar_one_or_none()

    async def create(self, data):
        async with get_session() as session:
            module = Module(**data.model_dump())

            session.add(module)
            await session.commit()
            await session.refresh(module)

            return module

    async def update(self, module_id: int, data):
        async with get_session() as session:
            module = await session.get(Module, module_id)
            if not module:
                return None
            
            payload = data.model_dump(exclude_unset=True)
            for key, value in payload.items():
                setattr(module, key, value)

            await session.commit()
            await session.refresh(module)

            return module

    async def delete(self, module_id: int):
        async with get_session() as session:
            module = await session.get(Module, module_id)
            if not module:
                return False

            await session.delete(module)
            await session.commit()
            return True
