from contextlib import asynccontextmanager
from fastapi import FastAPI
from sqlalchemy.orm import Session
from app.db import Base,engine,SessionLocal
from app.models import User,UserRole
from app.routes.auth import router as auth_router
from app.routes.visitor import router as visitor_router
from app.routes.visit import router as visit_router
from app.routes.report import router as report_router
from app.utils.auth import hash_password

# create tables
Base.metadata.create_all(bind=engine)

# create default admin
def create_default_admin():
    db:Session=SessionLocal()
    try:
        admin=db.query(User).filter(User.email=="admin@gmail.com").first()
        if not admin:
            admin=User(
                name="Admin",
                email="admin@gmail.com",
                password=hash_password("admin123"),
                role=UserRole.ADMIN
            )
            db.add(admin)
            db.commit()
            print("default admin created")
        else:
            print("default admin already exists")
    finally:
        db.close()

create_default_admin()


app=FastAPI(
    title="Visitor Management System API",
    version="1.0.0",
    
)

# include routers
app.include_router(auth_router)
app.include_router(visitor_router)
app.include_router(visit_router)
app.include_router(report_router)

# root endpoint
@app.get("/")
def root():
    return{"message":"visitor management system api is running"}