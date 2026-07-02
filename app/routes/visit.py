from fastapi import APIRouter,Depends,status,Query
from sqlalchemy.orm import Session
from datetime import date
from app.db import get_db
from app.schemas.visit import VisitCreateSchema,VisitUpdateSchema,VisitResponseSchema
from app.models import VisitStatus
from app.services.visit_service import create_visit_service,get_all_visits_service,get_visit_by_id_service,update_visit_service
from app.utils.auth import admin_or_receptionist_required

router=APIRouter(prefix="/visits",tags=["Visits"])


# create visit
@router.post("",response_model=VisitResponseSchema,status_code=status.HTTP_201_CREATED)
def create_visit(visit:VisitCreateSchema,db:Session=Depends(get_db),current_user=Depends(admin_or_receptionist_required)):
    return create_visit_service(visit,db)


# get all visits
@router.get("")
def get_all_visits(visit_date:date=Query(None),visit_status:VisitStatus=Query(None),today:bool=Query(False),page:int=Query(1,ge=1),limit:int=Query(10,ge=1),db:Session=Depends(get_db),current_user=Depends(admin_or_receptionist_required)):
    return get_all_visits_service(db,visit_date,visit_status,today,page,limit)


# get visit by id
@router.get("/{visit_id}",response_model=VisitResponseSchema)
def get_visit_by_id(visit_id:int,db:Session=Depends(get_db),current_user=Depends(admin_or_receptionist_required)):
    return get_visit_by_id_service(visit_id,db)


# update visit
@router.put("/{visit_id}",response_model=VisitResponseSchema)
def update_visit(visit_id:int,visit:VisitUpdateSchema,db:Session=Depends(get_db),current_user=Depends(admin_or_receptionist_required)):
    return update_visit_service(visit_id,visit,db)