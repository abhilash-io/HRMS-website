from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from datetime import date as dt_date
from . import repository
from employee.repository import get_by_id, get_by_code


def mark_attendance(db: Session, data):
    # 🔹 Find employee using business code
    employee = get_by_code(db, data.employee_code)

    if not employee:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee with given code not found"
        )

    if employee.is_deleted:
        raise HTTPException(
            status_code=400,
            detail="Cannot mark attendance for deleted employee"
        )

    # 🔹 Prevent duplicate attendance
    if repository.exists(db, employee.id, data.date):
        raise HTTPException(
            status_code=409,
            detail="Attendance already marked for this date"
        )

    # 🔹 Convert employee_code → employee_id
    attendance_data = {
        "employee_id": employee.id,
        "date": data.date,
        "status": data.status,
    }

    return repository.create(db, attendance_data)

def get_attendance(db: Session, employee_id=None, date=None):
    return repository.filter_attendance(db, employee_id, date)


def get_present_summary(db: Session, employee_id: int):
    employee = get_by_id(db, employee_id)
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")

    total = repository.count_present_days(db, employee_id)

    return {
        "employee_id": employee_id,
        "total_present_days": total
    }


def get_today_summary(db: Session):
    today = dt_date.today()
    present, absent = repository.count_today_status(db, today)

    return {
        "date": today,
        "present": present,
        "absent": absent
    }
