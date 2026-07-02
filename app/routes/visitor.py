from fastapi import APIRouter,Depends,status,Query
from sqlalchemy.orm import Session
from app.db import get_db
from app.schemas.visitor import VisitorCreateSchema,VisitorUpdateSchema,VisitorResponseSchema
from app.services.visitor_service import create_visitor_service,get_all_visitors_service,get_visitor_by_id_service,update_visitor_service,delete_visitor_service
from app.utils.auth import admin_or_receptionist_required

router=APIRouter(prefix="/visitors",tags=["Visitors"])


# create visitor
@router.post("",response_model=VisitorResponseSchema,status_code=status.HTTP_201_CREATED)
def create_visitor(visitor:VisitorCreateSchema,db:Session=Depends(get_db),current_user=Depends(admin_or_receptionist_required)):
    return create_visitor_service(visitor,db)


# get all visitors
@router.get("")
def get_all_visitors(search:str=Query(None),page:int=Query(1,ge=1),limit:int=Query(10,ge=1),db:Session=Depends(get_db),current_user=Depends(admin_or_receptionist_required)):
    return get_all_visitors_service(db,search,page,limit)


# get visitor by id
@router.get("/{visitor_id}",response_model=VisitorResponseSchema)
def get_visitor_by_id(visitor_id:int,db:Session=Depends(get_db),current_user=Depends(admin_or_receptionist_required)):
    return get_visitor_by_id_service(visitor_id,db)


# update visitor
@router.put("/{visitor_id}",response_model=VisitorResponseSchema)
def update_visitor(visitor_id:int,visitor:VisitorUpdateSchema,db:Session=Depends(get_db),current_user=Depends(admin_or_receptionist_required)):
    return update_visitor_service(visitor_id,visitor,db)


# delete visitor
@router.delete("/{visitor_id}")
def delete_visitor(visitor_id:int,db:Session=Depends(get_db),current_user=Depends(admin_or_receptionist_required)):
    return delete_visitor_service(visitor_id,db)