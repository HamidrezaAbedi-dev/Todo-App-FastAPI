from fastapi import FastAPI
from contextlib import asynccontextmanager
from core.database import Base, engine
from tasks.routes import router as tasks_routes

tags_metadata = []

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("start app")
    Base.metadata.create_all(engine)
    yield
    print("stop app")

app = FastAPI(lifespan=lifespan, openapi_tags=tags_metadata)

app.include_router(tasks_routes, prefix="/api/v1")
