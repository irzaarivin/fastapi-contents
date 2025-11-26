from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional

router = APIRouter(prefix="/sub-modules", tags=["Sub Modules"])

class CreateSubmoduleRequest(BaseModel):
    title: str
    module_id: int

class UpdateSubmoduleRequest(BaseModel):
    title: Optional[str] = None

def routes(app, controllers=None, middlewares=None):
    controller = controllers["submodule"]

    # methods = [m for m in dir(controller) if callable(getattr(controller, m)) and not m.startswith("__")]
    # print(methods)

    @router.get("/")
    async def lists():
        return await controller.lists()

    @router.get("/{module_id}")
    async def get(module_id: int):
        result = await controller.get(module_id)
        if not result:
            raise HTTPException(status_code=404, detail="Sub Module not found")
        return result

    @router.post("/")
    async def create(data: CreateSubmoduleRequest):
        return await controller.create(data)

    @router.put("/{submodule_id}")
    async def update(submodule_id: int, data: UpdateSubmoduleRequest):
        return await controller.update(submodule_id, data)

    @router.delete("/{submodule_id}")
    async def delete(submodule_id: int):
        """Hapus module"""
        return await controller.delete(submodule_id)

    app.include_router(router)
