# app/api/v1/endpoints/user.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.create_user import UserDetail, CreatedUser
from app.crud.user import get_user_by_username, create_user

router = APIRouter()

@router.post("/signup", response_model=CreatedUser)
async def create_user_endpoint(
    user: UserDetail,
    db: AsyncSession = Depends(get_db)
):
    existing_user = await get_user_by_username(db, user.username)

    if existing_user:
        raise HTTPException(status_code=400, detail="Username already exists")

    new_user = await create_user(
        db=db,
        username=user.username,
        password=user.password
    )

    return CreatedUser(
        id=new_user.id,
        username=new_user.username
    )