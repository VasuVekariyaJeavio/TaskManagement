from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, EmailStr, Field
from sqlalchemy.orm import Session
from starlette import status
from .auth import bcrypt_context
from ..database import get_db
from ..models import Users
from .auth import get_current_user

router = APIRouter(
    prefix="/users",
    tags=["users"]
)

class UserResponse(BaseModel):
    id: int
    email: EmailStr
    is_active: bool

    class Config:
        from_attributes = True

class UserVerification(BaseModel):
    password: str = Field(min_length=3)
    new_password: str = Field(min_length=8)
        

db_dependency = Annotated[Session, Depends(get_db)]
user_dependency = Annotated[dict, Depends(get_current_user)]

@router.get("/me", response_model=UserResponse)
async def get_current_user_profile(
    db: db_dependency,
    user: user_dependency
):
    db_user = db.query(Users).filter(
        Users.id == user["id"]
    ).first()

    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return db_user

@router.put("/password", status_code=status.HTTP_204_NO_CONTENT)
async def change_password(
    user: user_dependency,
    db: db_dependency,
    user_verification: UserVerification
):
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication Failed"
        )

    user_model = db.query(Users).filter(
        Users.id == user.get("id")
    ).first()

    if not user_model:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    # verify current password
    if not bcrypt_context.verify(
        user_verification.password,
        user_model.hashed_password
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect current password"
        )

    # update password
    user_model.hashed_password = bcrypt_context.hash(
        user_verification.new_password
    )

    db.commit()
