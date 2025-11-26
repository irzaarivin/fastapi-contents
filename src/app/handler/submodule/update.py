from fastapi import HTTPException

class UpdateSubmoduleHandler:
    def __init__(self, repository):
        self.submodule = repository['submodule']

    async def execute(self, submodule_id: int, data):
        existing = await self.submodule.get_by_id(submodule_id)
        if not existing:
            raise HTTPException(status_code=404, detail="Sub Module not found")

        updated = await self.submodule.update(submodule_id, data)
        return {"message": "Sub Module updated successfully", "data": updated}
