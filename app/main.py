from fastapi import FastAPI
from app.db.base import Base
from app.db.session import engine
from app.api import user_creation, login

app = FastAPI()


@app.on_event("startup")
async def on_startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


app.include_router(user_creation.router)
app.include_router(login.router)
