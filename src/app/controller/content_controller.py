class ContentController:
    def __init__(self, handlers):
        self.content = handlers['content']

    async def lists(self):
        return await self.content["list"].execute()
    
    async def updateScenario(self, id, data):
        return await self.content["updateScenario"].execute(id, data)

    # async def get(self, module_id: int):
    #     return await self.module["get"].execute(module_id)

    # async def create(self, data):
    #     return await self.module["create"].execute(data)

    # async def update(self, module_id: int, data):
    #     return await self.module["update"].execute(module_id, data)

    # async def delete(self, module_id: int):
    #     return await self.module["delete"].execute(module_id)
