from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import date
from app.models import Visitor,Visit,VisitStatus

# dashboard report
def dashboard_report_service(db:Session):

    total_visitors=db.query(func.count(Visitor.id)).scalar()

    total_visits=db.query(func.count(Visit.id)).scalar()

    today_visitors=db.query(func.count(Visit.id)).filter(Visit.visit_date==date.today()).scalar()

    scheduled_visits=db.query(func.count(Visit.id)).filter(Visit.status==VisitStatus.SCHEDULED).scalar()

    checked_in_visits=db.query(func.count(Visit.id)).filter(Visit.status==VisitStatus.CHECKED_IN).scalar()

    checked_out_visits=db.query(func.count(Visit.id)).filter(Visit.status==VisitStatus.CHECKED_OUT).scalar()

    cancelled_visits=db.query(func.count(Visit.id)).filter(Visit.status==VisitStatus.CANCELLED).scalar()

    return{
        "total_visitors":total_visitors,
        "total_visits":total_visits,
        "today_visitors":today_visitors,
        "scheduled_visits":scheduled_visits,
        "checked_in_visits":checked_in_visits,
        "checked_out_visits":checked_out_visits,
        "cancelled_visits":cancelled_visits
    }