from sqlalchemy.orm import Session
from . import repository


def get_dashboard_summary(db: Session):
    total, active, deleted = repository.employee_counts(db)
    present, absent = repository.today_attendance_counts(db)

    return {
        "total_employees": total,
        "active_employees": active,
        "deleted_employees": deleted,
        "present_today": present,
        "absent_today": absent
    }