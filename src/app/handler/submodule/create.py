class CreateSubmoduleHandler:
    def __init__(self, repository):
        self.submodule = repository['submodule']

    async def execute(self, data):
        new_submodule = await self.submodule.create(data)
        return {"message": "Sub Module created successfully", "data": new_submodule}
