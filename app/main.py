from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.routers import users


@asynccontextmanager
async def lifespan(app: FastAPI):
    # startup / teardown hooks (e.g. DB connection pool) go here
    yield


app = FastAPI(
    title="RepoOps Copilot API",
    version="0.1.0",
    lifespan=lifespan,
)

app.include_router(users.router)


@app.get("/health", tags=["meta"])
def health() -> dict:
    return {"status": "ok"}
