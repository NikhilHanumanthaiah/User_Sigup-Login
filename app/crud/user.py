# app/crud/user.py
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.db.models import User
from app.core.security import hash_password

async def get_user_by_username(db: AsyncSession, username: str):
    result = await db.execute(select(User).where(User.username == username))
    return result.scalar_one_or_none()

async def create_user(db: AsyncSession, username: str, password: str):
    new_user = User(
        username=username,
        password_hash=hash_password(password)
    )
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    return new_user