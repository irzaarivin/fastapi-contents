from sqlalchemy.orm import DeclarativeBase
from src.app.model.module import Module
from src.app.model.submodule import Submodule
from src.app.model.content import Content

class Base(DeclarativeBase):
    pass

async def model():
    return {
        "User": Module,
        "Submodule": Submodule,
        "Content": Content,
        "Base": Base,
    }
