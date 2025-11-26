class ListContentHandler:
    def __init__(self, repository):
        self.content = repository['content']

    async def execute(self):
        return await self.content.get_all()
