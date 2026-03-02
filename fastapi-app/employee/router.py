from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from database import get_db
from . import service, schema

router = APIRouter(prefix="/employees", tags=["Employees"])


@router.post("/", response_model=schema.EmployeeResponse, status_code=201)
def create_employee(employee: schema.EmployeeCreate, db: Session = Depends(get_db)):
    return service.create_employee(db, employee)

@router.get("/", response_model=list[schema.EmployeeResponse])
def list_employees(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, le=100),
    db: Session = Depends(get_db)
):
    return service.list_employees(db, skip, limit)


@router.delete("/{employee_id}", status_code=204)
def delete_employee(employee_id: int, db: Session = Depends(get_db)):
    service.delete_employee(db, employee_id)

@router.post("/restore/{employee_id}")
def restore_employee(employee_id: int, db: Session = Depends(get_db)):
    service.restore_employee(db, employee_id)
    return {"message": "Employee restored successfully"}