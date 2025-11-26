from .module_controller import ModuleController
from .submodule_controller import SubmoduleController
from .content_controller import ContentController

def register_controllers(handlers):
    controllers = {
        "module": ModuleController(handlers),
        "submodule": SubmoduleController(handlers),
        "content": ContentController(handlers)
    }

    return controllers
