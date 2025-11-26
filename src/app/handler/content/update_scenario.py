class UpdateScenarioContentHandler:
    def __init__(self, repository):
        self.content = repository['content']

    async def execute(self, id, data):
        content = self.content.find(id)
        if not content:
            raise ValueError('Tidak ada data yang tersedia')
        
        return await self.content.updateOneField(id, 'scenario', data)
