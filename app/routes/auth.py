from fastapi import APIRouter,Depends,status
from sqlalchemy.orm import Session
from app.db import get_db
from app.schemas.auth import UserRegisterSchema,UserLoginSchema,UserResponseSchema,TokenSchema
from app.services.auth_service import register_service,login_service
from app.utils.auth import admin_required

router=APIRouter(prefix="/auth",tags=["Authentication"])


# register user
@router.post("/register",response_model=UserResponseSchema,status_code=status.HTTP_201_CREATED)
def register(user:UserRegisterSchema,db:Session=Depends(get_db),current_user=Depends(admin_required)):
    return register_service(user,db)


# login
@router.post("/login",response_model=TokenSchema)
def login(user:UserLoginSchema,db:Session=Depends(get_db)):
    return login_service(user,db)