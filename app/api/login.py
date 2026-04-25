from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.create_user import UserDetail
from app.crud.user import get_user_by_username
from app.core.security import verify_password, hash_password

router = APIRouter()


@router.post("/login")
async def login_user(User: UserDetail, db: AsyncSession = Depends(get_db)):

    existing_user = await get_user_by_username(db, User.username)

    if not existing_user:
        raise HTTPException(
            status_code=404, detail=f"The username {User.username} does not exist"
        )

    result = verify_password(User.password, existing_user.password_hash)

    if result:
        return {"message": "Login success", "user_name": existing_user.username}
    else:
        raise HTTPException(
            status_code=404, detail=f"The password for {User.username} is incorrect"
        )
