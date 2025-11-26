import uvicorn
from fastapi import FastAPI
from contextlib import asynccontextmanager
from fastapi.middleware.cors import CORSMiddleware
from src.infrastructure.config.config import settings
from src.infrastructure.databases.database import init_db
from src.infrastructure.minio.minio_client import init_minio
from src.app.route import register_routes
from src.app.handler import register_handlers
from src.app.controller import register_controllers
from src.app.repository import register_repositories

app = FastAPI(title="Contents API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.APP_ORIGIN],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    await init_minio()
    print("Database and MinIO initialized.")
    yield
    print("shutdown")

repositories = register_repositories()
handlers = register_handlers(repositories)
controllers = register_controllers(handlers)
register_routes(app, controllers)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=settings.APP_PORT)