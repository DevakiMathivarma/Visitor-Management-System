from pydantic import BaseModel,EmailStr,Field,ConfigDict
from app.models import UserRole

# register schema
class UserRegisterSchema(BaseModel):
    name:str=Field(...,min_length=3,max_length=100)
    email:EmailStr
    password:str=Field(...,min_length=6,max_length=100)
    role:UserRole=UserRole.RECEPTIONIST

# login schema
class UserLoginSchema(BaseModel):
    email:EmailStr
    password:str

# user response schema
class UserResponseSchema(BaseModel):
    id:int
    name:str
    email:EmailStr
    role:UserRole

    model_config=ConfigDict(from_attributes=True)

# token schema
class TokenSchema(BaseModel):
    access_token:str
    token_type:str

# token payload schema
class TokenDataSchema(BaseModel):
    email:str|None=None