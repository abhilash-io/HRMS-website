from sqlalchemy.orm import Session
from .model import Employee


def get_by_code(db: Session, employee_code: str):
    return db.query(Employee).filter(
        Employee.employee_code == employee_code,
        Employee.is_deleted == False
    ).first()


def get_by_id(db: Session, employee_id: int):
    return db.query(Employee).filter(
        Employee.id == employee_id
    ).first()


def get_all(db: Session, skip: int = 0, limit: int = 10):
    return (
        db.query(Employee)
        .filter(Employee.is_deleted == False)
        .offset(skip)
        .limit(limit)
        .all()
    )


def create(db: Session, employee_data):
    employee = Employee(**employee_data.dict())
    db.add(employee)
    db.commit()
    db.refresh(employee)
    return employee


def soft_delete(db: Session, employee: Employee):
    employee.is_deleted = True
    db.commit()
    db.refresh(employee)

def restore(db: Session, employee: Employee):
    employee.is_deleted = False
    db.commit()
    db.refresh(employee)