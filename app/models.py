from sqlalchemy import Column,Integer,String,Date,Time,DateTime,ForeignKey,Enum,Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db import Base
import enum

# user role enum
class UserRole(str,enum.Enum):
    ADMIN="Admin"
    RECEPTIONIST="Receptionist"

# visit status enum
class VisitStatus(str,enum.Enum):
    SCHEDULED="Scheduled"
    CHECKED_IN="Checked In"
    CHECKED_OUT="Checked Out"
    CANCELLED="Cancelled"


# user model
class User(Base):
    __tablename__="users"

    id=Column(Integer,primary_key=True,index=True)
    name=Column(String(100),nullable=False)
    email=Column(String(255),unique=True,index=True,nullable=False)
    password=Column(String(255),nullable=False)
    role=Column(Enum(UserRole),nullable=False,default=UserRole.RECEPTIONIST)
    created_at=Column(DateTime(timezone=True),server_default=func.now())
    updated_at=Column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now())


# visitor model
class Visitor(Base):
    __tablename__="visitors"

    id=Column(Integer,primary_key=True,index=True)
    name=Column(String(100),nullable=False,index=True)
    phone=Column(String(15),unique=True,index=True,nullable=False)
    email=Column(String(255),unique=True,index=True,nullable=False)
    company=Column(String(150),nullable=False)
    purpose_of_visit=Column(Text,nullable=False)
    created_at=Column(DateTime(timezone=True),server_default=func.now())
    updated_at=Column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now())

    visits=relationship("Visit",back_populates="visitor",cascade="all, delete-orphan")

# visit model
class Visit(Base):
    __tablename__="visits"

    id=Column(Integer,primary_key=True,index=True)
    visitor_id=Column(Integer,ForeignKey("visitors.id",ondelete="CASCADE"),nullable=False)
    host_name=Column(String(100),nullable=False)
    department=Column(String(100),nullable=False)
    visit_date=Column(Date,nullable=False,index=True)
    check_in=Column(Time,nullable=True)
    check_out=Column(Time,nullable=True)
    status=Column(Enum(VisitStatus),nullable=False,default=VisitStatus.SCHEDULED,index=True)
    created_at=Column(DateTime(timezone=True),server_default=func.now())
    updated_at=Column(DateTime(timezone=True),server_default=func.now(),onupdate=func.now())

    visitor=relationship("Visitor",back_populates="visits")