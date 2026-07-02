from fastapi import HTTPException,status
from sqlalchemy.orm import Session
from app.models import Visitor,Visit,VisitStatus
from app.schemas.visit import VisitCreateSchema,VisitUpdateSchema
from datetime import date

# create visit
def create_visit_service(visit:VisitCreateSchema,db:Session):

    visitor=db.query(Visitor).filter(Visitor.id==visit.visitor_id).first()

    if not visitor:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="visitor not found")

    active_visit=db.query(Visit).filter(Visit.visitor_id==visit.visitor_id,Visit.status.in_([VisitStatus.SCHEDULED,VisitStatus.CHECKED_IN])).first()

    if active_visit:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="visitor already has an active visit")

    if visit.check_in and visit.check_out and visit.check_out<=visit.check_in:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="check out time must be greater than check in time")

    if visit.status==VisitStatus.CHECKED_OUT and visit.check_in is None:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="cannot check out before checking in")

    new_visit=Visit(
        visitor_id=visit.visitor_id,
        host_name=visit.host_name,
        department=visit.department,
        visit_date=visit.visit_date,
        check_in=visit.check_in,
        check_out=visit.check_out,
        status=visit.status
    )

    db.add(new_visit)
    db.commit()
    db.refresh(new_visit)

    return new_visit


# get all visits
def get_all_visits_service(db:Session,visit_date:date=None,visit_status:VisitStatus=None,today:bool=False,page:int=1,limit:int=10):

    query=db.query(Visit)

    if visit_date:
        query=query.filter(Visit.visit_date==visit_date)

    if visit_status:
        query=query.filter(Visit.status==status)

    if today:
        query=query.filter(Visit.visit_date==date.today())

    total_records=query.count()

    visits=query.offset((page-1)*limit).limit(limit).all()

    return{
        "total_records":total_records,
        "page":page,
        "limit":limit,
        "data":visits
    }


# get visit by id
def get_visit_by_id_service(visit_id:int,db:Session):

    visit=db.query(Visit).filter(Visit.id==visit_id).first()

    if not visit:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="visit not found")

    return visit

# update visit
def update_visit_service(visit_id:int,visit_data:VisitUpdateSchema,db:Session):

    visit=db.query(Visit).filter(Visit.id==visit_id).first()

    if not visit:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="visit not found")

    update_data=visit_data.model_dump(exclude_unset=True)

    check_in=update_data.get("check_in",visit.check_in)
    check_out=update_data.get("check_out",visit.check_out)
    status_value=update_data.get("status",visit.status)

    if check_in and check_out and check_out<=check_in:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="check out time must be greater than check in time")

    if status_value==VisitStatus.CHECKED_OUT and check_in is None:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="cannot check out before checking in")

    for key,value in update_data.items():
        setattr(visit,key,value)

    db.commit()
    db.refresh(visit)

    return visit