from fastapi import HTTPException

class DeleteSubmoduleHandler:
    def __init__(self, repository):
        self.submodule = repository['submodule']

    async def execute(self, submodule_id: int):
        submodule = await self.submodule.get_by_id(submodule_id)
        if not submodule:
            raise HTTPException(status_code=404, detail="Sub Module not found")

        await self.submodule.delete(submodule_id)
        return {"message": "Sub Module deleted successfully"}
