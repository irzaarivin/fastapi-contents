from fastapi import HTTPException

class UpdateModuleHandler:
    def __init__(self, repository):
        self.module = repository['module']

    async def execute(self, module_id: int, data):
        existing = await self.module.get_by_id(module_id)
        if not existing:
            raise HTTPException(status_code=404, detail="Module not found")

        updated = await self.module.update(module_id, data)
        return {"message": "Module updated successfully", "data": updated}
