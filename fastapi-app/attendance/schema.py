from pydantic import BaseModel
from datetime import date
from .model import AttendanceStatus


class AttendanceCreate(BaseModel):
    employee_code: str
    date: date
    status: AttendanceStatus


class EmployeeInfo(BaseModel):
    id: int
    employee_code: str
    full_name: str
    is_deleted: bool

    class Config:
        from_attributes = True


class AttendanceResponse(BaseModel):
    id: int
    date: date
    status: AttendanceStatus
    employee: EmployeeInfo

    class Config:
        from_attributes = True