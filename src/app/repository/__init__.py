from src.app.repository.module_repository import ModuleRepository
from src.app.repository.submodule_repository import SubmoduleRepository
from src.app.repository.content_repository import ContentRepository

def register_repositories():
    return {
        "module": ModuleRepository(),
        'submodule': SubmoduleRepository(),
        'content': ContentRepository()
    }