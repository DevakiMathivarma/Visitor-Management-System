from fastapi import HTTPException,status
from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.models import Visitor
from app.schemas.visitor import VisitorCreateSchema,VisitorUpdateSchema

# create visitor
def create_visitor_service(visitor:VisitorCreateSchema,db:Session):

    existing_email=db.query(Visitor).filter(Visitor.email==visitor.email).first()
    if existing_email:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="email already exists")

    existing_phone=db.query(Visitor).filter(Visitor.phone==visitor.phone).first()
    if existing_phone:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="phone number already exists")

    new_visitor=Visitor(
        name=visitor.name,
        phone=visitor.phone,
        email=visitor.email,
        company=visitor.company,
        purpose_of_visit=visitor.purpose_of_visit
    )

    db.add(new_visitor)
    db.commit()
    db.refresh(new_visitor)

    return new_visitor


# get all visitors with search and pagination
def get_all_visitors_service(db:Session,search:str=None,page:int=1,limit:int=10):

    query=db.query(Visitor)

    if search:
        query=query.filter(or_(Visitor.name.ilike(f"%{search}%"),Visitor.phone.ilike(f"%{search}%")))

    total_records=query.count()

    visitors=query.offset((page-1)*limit).limit(limit).all()

    return{
        "total_records":total_records,
        "page":page,
        "limit":limit,
        "data":visitors
    }

# get visitor by id
def get_visitor_by_id_service(visitor_id:int,db:Session):

    visitor=db.query(Visitor).filter(Visitor.id==visitor_id).first()

    if not visitor:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="visitor not found")

    return visitor


# update visitor
def update_visitor_service(visitor_id:int,visitor_data:VisitorUpdateSchema,db:Session):

    visitor=db.query(Visitor).filter(Visitor.id==visitor_id).first()

    if not visitor:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="visitor not found")

    if visitor_data.email and visitor_data.email!=visitor.email:
        existing_email=db.query(Visitor).filter(Visitor.email==visitor_data.email).first()
        if existing_email:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="email already exists")

    if visitor_data.phone and visitor_data.phone!=visitor.phone:
        existing_phone=db.query(Visitor).filter(Visitor.phone==visitor_data.phone).first()
        if existing_phone:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="phone number already exists")

    update_data=visitor_data.model_dump(exclude_unset=True)

    for key,value in update_data.items():
        setattr(visitor,key,value)

    db.commit()
    db.refresh(visitor)

    return visitor


# delete visitor
def delete_visitor_service(visitor_id:int,db:Session):

    visitor=db.query(Visitor).filter(Visitor.id==visitor_id).first()

    if not visitor:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="visitor not found")

    db.delete(visitor)
    db.commit()

    return{"message":"visitor deleted successfully"}