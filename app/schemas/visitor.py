from pydantic import BaseModel,EmailStr,Field,ConfigDict,field_validator
from typing import Optional
from datetime import datetime
import re

# create visitor schema
class VisitorCreateSchema(BaseModel):
    name:str=Field(...,min_length=3,max_length=100)
    phone:str=Field(...,min_length=10,max_length=10)
    email:EmailStr
    company:str=Field(...,min_length=2,max_length=150)
    purpose_of_visit:str=Field(...,min_length=3,max_length=500)

    @field_validator("phone")
    @classmethod
    def validate_phone(cls,value):
        if not re.fullmatch(r"^[6-9]\d{9}$",value):
            raise ValueError("phone number must contain exactly 10 digits and start with 6,7,8 or 9")
        return value


# update visitor schema
class VisitorUpdateSchema(BaseModel):
    name:Optional[str]=Field(None,min_length=3,max_length=100)
    phone:Optional[str]=Field(None,min_length=10,max_length=10)
    email:Optional[EmailStr]=None
    company:Optional[str]=Field(None,min_length=2,max_length=150)
    purpose_of_visit:Optional[str]=Field(None,min_length=3,max_length=500)

    @field_validator("phone")
    @classmethod
    def validate_phone(cls,value):
        if value is not None and not re.fullmatch(r"^[6-9]\d{9}$",value):
            raise ValueError("phone number must contain exactly 10 digits and start with 6,7,8 or 9")
        return value


# visitor response schema
class VisitorResponseSchema(BaseModel):
    id:int
    name:str
    phone:str
    email:EmailStr
    company:str
    purpose_of_visit:str
    created_at:datetime
    updated_at:datetime

    model_config=ConfigDict(from_attributes=True)