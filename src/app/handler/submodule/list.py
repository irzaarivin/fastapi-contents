class ListSubmoduleHandler:
    def __init__(self, repository):
        self.submodule = repository['submodule']

    async def execute(self):
        return await self.submodule.get_all()
