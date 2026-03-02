from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import date
from employee.model import Employee
from attendance.model import Attendance


def employee_counts(db: Session):
    total = db.query(func.count(Employee.id)).scalar()

    active = db.query(func.count(Employee.id)).filter(
        Employee.is_deleted == False
    ).scalar()

    deleted = db.query(func.count(Employee.id)).filter(
        Employee.is_deleted == True
    ).scalar()

    return total or 0, active or 0, deleted or 0


def today_attendance_counts(db: Session):
    from datetime import date
    today = date.today()

    present = (
        db.query(func.count(Attendance.id))
        .join(Employee)
        .filter(
            Attendance.date == today,
            Attendance.status == "Present",
            Employee.is_deleted == False
        )
        .scalar()
    )

    absent = (
        db.query(func.count(Attendance.id))
        .join(Employee)
        .filter(
            Attendance.date == today,
            Attendance.status == "Absent",
            Employee.is_deleted == False
        )
        .scalar()
    )

    return present or 0, absent or 0