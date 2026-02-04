from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from typing import Optional, List

from .models import Employee
from .repo import (
    create_employee_db, get_employee_db, list_employees_db,
    update_employee_db, delete_employee_db
)

app = FastAPI(title="Employee Management API", version="1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # limit in prod
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class EmployeeCreate(BaseModel):
    emp_id: int = Field(..., ge=1)
    name: str
    role: str
    salary: float = Field(..., ge=0)
    email: Optional[str] = None

class EmployeeUpdate(BaseModel):
    name: Optional[str] = None
    role: Optional[str] = None
    salary: Optional[float] = Field(None, ge=0)
    email: Optional[str] = None

class EmployeeOut(BaseModel):
    emp_id: int
    name: str
    role: str
    salary: float
    email: Optional[str]

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/employees", response_model=EmployeeOut, status_code=201)
def create_employee(data: EmployeeCreate):
    exists = get_employee_db(data.emp_id)
    if exists:
        raise HTTPException(status_code=400, detail="Employee ID already exists")
    emp = Employee(emp_id=data.emp_id, name=data.name, role=data.role, salary=data.salary, email=data.email)
    return create_employee_db(emp).__dict__

@app.get("/employees", response_model=List[EmployeeOut])
def list_employees():
    return [e.__dict__ for e in list_employees_db()]

@app.get("/employees/{emp_id}", response_model=EmployeeOut)
def get_employee(emp_id: int):
    emp = get_employee_db(emp_id)
    if not emp:
        raise HTTPException(status_code=404, detail="Not Found")
    return emp.__dict__

@app.put("/employees/{emp_id}", response_model=EmployeeOut)
def update_employee(emp_id: int, data: EmployeeUpdate):
    emp = get_employee_db(emp_id)
    if not emp:
        raise HTTPException(status_code=404, detail="Not Found")
    if data.name is not None:
        emp.name = data.name
    if data.role is not None:
        emp.role = data.role
    if data.salary is not None:
        emp.salary = data.salary
    if data.email is not None:
        emp.email = data.email
    return update_employee_db(emp).__dict__

@app.delete("/employees/{emp_id}")
def delete_employee(emp_id: int):
    ok = delete_employee_db(emp_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Not Found")
    return {"deleted": True}

# Serve static frontend
app.mount("/", StaticFiles(directory="app/static", html=True), name="static")
