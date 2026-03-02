from sqlalchemy.orm import Session, joinedload
from sqlalchemy import func
from .model import Attendance
from employee.model import Employee


def create(db: Session, data: dict):
    attendance = Attendance(**data)
    db.add(attendance)
    db.commit()
    db.refresh(attendance)
    return attendance


def exists(db: Session, employee_id: int, date):
    return db.query(Attendance).filter(
        Attendance.employee_id == employee_id,
        Attendance.date == date
    ).first()


# 🔹 Filter attendance
def filter_attendance(db: Session, employee_id=None, date=None):
    query = db.query(Attendance).options(
        joinedload(Attendance.employee)
    )

    if employee_id:
        query = query.filter(Attendance.employee_id == employee_id)

    if date:
        query = query.filter(Attendance.date == date)

    return query.all()


# 🔹 Count present days per employee
def count_present_days(db: Session, employee_id: int):
    return db.query(func.count(Attendance.id)).filter(
        Attendance.employee_id == employee_id,
        Attendance.status == "Present"
    ).scalar()


# 🔹 Count today's attendance summary
def count_today_status(db: Session, today):
    present = db.query(func.count(Attendance.id)).filter(
        Attendance.date == today,
        Attendance.status == "Present"
    ).scalar()

    absent = db.query(func.count(Attendance.id)).filter(
        Attendance.date == today,
        Attendance.status == "Absent"
    ).scalar()

    return present or 0, absent or 0