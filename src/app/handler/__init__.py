# MODULE
from src.app.handler.module.create import CreateModuleHandler
from src.app.handler.module.list import ListModuleHandler
from src.app.handler.module.get import GetModuleHandler
from src.app.handler.module.update import UpdateModuleHandler
from src.app.handler.module.delete import DeleteModuleHandler

# SUB MODULE
from src.app.handler.submodule.create import CreateSubmoduleHandler
from src.app.handler.submodule.list import ListSubmoduleHandler
from src.app.handler.submodule.delete import DeleteSubmoduleHandler
from src.app.handler.submodule.update import UpdateSubmoduleHandler

# CONTENT
from src.app.handler.content.list import ListContentHandler
from src.app.handler.content.update_scenario import UpdateScenarioContentHandler

def register_handlers(repositories):

    return {
        "module": {
            "create": CreateModuleHandler(repositories),
            "list": ListModuleHandler(repositories),
            "get": GetModuleHandler(repositories),
            "update": UpdateModuleHandler(repositories),
            "delete": DeleteModuleHandler(repositories),
        },
        "submodule": {
            "create": CreateSubmoduleHandler(repositories),
            "list": ListSubmoduleHandler(repositories),
            "delete": DeleteSubmoduleHandler(repositories),
            "update": UpdateSubmoduleHandler(repositories)
        },
        "content": {
            "list": ListContentHandler(repositories),
            'updateScenario': UpdateScenarioContentHandler(repositories)
        }
    }