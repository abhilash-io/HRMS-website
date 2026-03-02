from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from . import service

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


@router.get("/summary")
def get_dashboard_summary(db: Session = Depends(get_db)):
    return service.get_dashboard_summary(db)