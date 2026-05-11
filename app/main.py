from fastapi import FastAPI
import uvicorn
from app.db.database import engine
from app.model.base import Base
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)  # drop_all ЙЎҚ!
    yield
    
app = FastAPI(lifespan=lifespan)


if __name__ == "__main__":
    uvicorn.run("app.main:app", reload=True)