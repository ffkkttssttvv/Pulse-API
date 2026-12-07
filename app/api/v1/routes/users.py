from fastapi import APIRouter, HTTPException, status

from app.api.v1.deps import DbSession
from app.crud import user as user_crud
from app.schemas.user import UserCreate, UserRead

router = APIRouter(prefix="/users", tags=["users"])


@router.post("", response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def register(db: DbSession, data: UserCreate):
    if await user_crud.get_by_email(db, data.email):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered",
        )
    return await user_crud.create(db, data)