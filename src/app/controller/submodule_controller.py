class SubmoduleController:
    def __init__(self, handlers):
        self.submodule = handlers['submodule']

    async def lists(self):
        return await self.submodule["list"].execute()

    # async def get_module(self, module_id: int):
    #     return await self.submodule["get"].execute(module_id)

    async def create(self, data):
        return await self.submodule["create"].execute(data)

    async def update(self, submodule_id: int, data):
        return await self.submodule["update"].execute(submodule_id, data)

    async def delete(self, submodule_id: int):
        return await self.submodule["delete"].execute(submodule_id)
