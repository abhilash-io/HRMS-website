from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import Base, engine
from employee.router import router as employee_router
from attendance.router import router as attendance_router
from dashboard.router import router as dashboard_router


Base.metadata.create_all(bind=engine)

app = FastAPI(title="HRMS Lite API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(employee_router)
app.include_router(attendance_router)
app.include_router(dashboard_router)


@app.get("/")
def root():
    return {"message": "HRMS Lite API is running"}