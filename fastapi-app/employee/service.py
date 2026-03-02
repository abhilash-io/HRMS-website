from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from . import repository
from .schema import EmployeeCreate


def create_employee(db: Session, data: EmployeeCreate):
    existing = repository.get_by_code(db, data.employee_code)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Employee code already exists"
        )

    return repository.create(db, data)


def list_employees(db: Session, skip: int = 0, limit: int = 10):
    return repository.get_all(db, skip, limit)


def delete_employee(db: Session, employee_id: int):
    employee = repository.get_by_id(db, employee_id)

    if not employee:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found"
        )

    if employee.is_deleted:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Employee already deleted"
        )

    repository.soft_delete(db, employee)

def restore_employee(db: Session, employee_id: int):
    employee = repository.get_by_id(db, employee_id)

    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")

    if not employee.is_deleted:
        raise HTTPException(status_code=400, detail="Employee is not deleted")

    repository.restore(db, employee)