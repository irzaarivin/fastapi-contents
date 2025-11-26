class CreateModuleHandler:
    def __init__(self, repository):
        self.module = repository['module']

    async def execute(self, data):
        new_module = await self.module.create(data)
        return {"message": "Module created successfully", "data": new_module}
