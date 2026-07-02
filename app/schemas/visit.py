from pydantic import BaseModel,Field,ConfigDict,model_validator
from typing import Optional
from datetime import date,time,datetime
from app.models import VisitStatus

# create visit schema
class VisitCreateSchema(BaseModel):
    visitor_id:int
    host_name:str=Field(...,min_length=3,max_length=100)
    department:str=Field(...,min_length=2,max_length=100)
    visit_date:date
    check_in:Optional[time]=None
    check_out:Optional[time]=None
    status:VisitStatus=VisitStatus.SCHEDULED

    @model_validator(mode="after")
    def validate_time(self):
        if self.check_in and self.check_out and self.check_out<=self.check_in:
            raise ValueError("check out time must be greater than check in time")
        return self


# update visit schema
class VisitUpdateSchema(BaseModel):
    host_name:Optional[str]=Field(None,min_length=3,max_length=100)
    department:Optional[str]=Field(None,min_length=2,max_length=100)
    visit_date:Optional[date]=None
    check_in:Optional[time]=None
    check_out:Optional[time]=None
    status:Optional[VisitStatus]=None

    @model_validator(mode="after")
    def validate_time(self):
        if self.check_in and self.check_out and self.check_out<=self.check_in:
            raise ValueError("check out time must be greater than check in time")
        return self


# visit response schema
class VisitResponseSchema(BaseModel):
    id:int
    visitor_id:int
    host_name:str
    department:str
    visit_date:date
    check_in:Optional[time]
    check_out:Optional[time]
    status:VisitStatus
    created_at:datetime
    updated_at:datetime

    model_config=ConfigDict(from_attributes=True)