class ListModuleHandler:
    def __init__(self, repository):
        self.module = repository['module']

    async def execute(self):
        return await self.module.get_all()
