from fastapi import APIRouter, Body, Depends, HTTPException
from pydantic import BaseModel
from typing import Optional
from pprint import pprint

router = APIRouter(prefix="/contents", tags=["Content"])

class CreateContentRequest(BaseModel):
    title: str

class UpdateContentRequest(BaseModel):
    title: Optional[str] = None

def routes(app, controllers=None, middlewares=None):
    controller = controllers["content"]

    # methods = [m for m in dir(controller) if callable(getattr(controller, m)) and not m.startswith("__")]
    # print(methods)

    @router.get("/")
    async def lists():
        return await controller.lists()
    
    @router.patch("/scenario/{id}")
    async def updateScenario(id: int, data: dict = Body(...)):
        return await controller.updateScenario(id, data)

    # @router.get("/{module_id}")
    # async def get(module_id: int):
    #     result = await controller.get(module_id)
    #     if not result:
    #         raise HTTPException(status_code=404, detail="Module not found")
    #     return result

    # @router.post("/")
    # async def create(data: CreateModuleRequest):
    #     return await controller.create(data)

    # @router.put("/{module_id}")
    # async def update(module_id: int, data: UpdateModuleRequest):
    #     """Update module"""
    #     return await controller.update(module_id, data)

    # @router.delete("/{module_id}")
    # async def delete(module_id: int):
    #     """Hapus module"""
    #     return await controller.delete(module_id)

    app.include_router(router)