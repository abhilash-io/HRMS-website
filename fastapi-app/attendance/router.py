from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from datetime import date
from database import get_db
from . import service, schema

router = APIRouter(prefix="/attendance", tags=["Attendance"])


@router.post("/", response_model=schema.AttendanceResponse, status_code=201)
def mark_attendance(attendance: schema.AttendanceCreate, db: Session = Depends(get_db)):
    return service.mark_attendance(db, attendance)


# 🔹 Filter endpoint
@router.get("/", response_model=list[schema.AttendanceResponse])
def get_attendance(
    employee_id: int | None = Query(default=None),
    date: date | None = Query(default=None),
    db: Session = Depends(get_db)
):
    return service.get_attendance(db, employee_id, date)


# 🔹 Present days summary
@router.get("/summary/{employee_id}")
def get_present_summary(employee_id: int, db: Session = Depends(get_db)):
    return service.get_present_summary(db, employee_id)