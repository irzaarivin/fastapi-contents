from fastapi import HTTPException

class DeleteModuleHandler:
    def __init__(self, repository):
        self.module = repository['module']

    async def execute(self, module_id: int):
        module = await self.module.get_by_id(module_id)
        if not module:
            raise HTTPException(status_code=404, detail="Module not found")

        await self.module.delete(module_id)
        return {"message": "Module deleted successfully"}
