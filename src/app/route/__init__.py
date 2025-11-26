from fastapi import APIRouter
from . import module, submodule, content

router = APIRouter()

def register_routes(app, controllers=None, middlewares=None):

    module.routes(app, controllers, middlewares)
    submodule.routes(app, controllers, middlewares)
    content.routes(app, controllers, middlewares)
    # submodule.register_submodule_routes(app, controllers, middlewares)