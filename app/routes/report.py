from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.db import get_db
from app.services.report_service import dashboard_report_service
from app.utils.auth import admin_or_receptionist_required

router=APIRouter(prefix="/reports",tags=["Reports"])

# dashboard report
@router.get("/dashboard")
def dashboard_report(db:Session=Depends(get_db),current_user=Depends(admin_or_receptionist_required)):
    return dashboard_report_service(db)