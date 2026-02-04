from typing import List, Optional
from .models import Employee
from .db import get_connection

def create_employee_db(emp: Employee) -> Employee:
    sql = "INSERT INTO employees (emp_id, name, role, salary, email) VALUES (%s, %s, %s, %s, %s)"
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (emp.emp_id, emp.name, emp.role, emp.salary, emp.email))
            conn.commit()
    return emp

def get_employee_db(emp_id: int) -> Optional[Employee]:
    sql = "SELECT emp_id, name, role, salary, email FROM employees WHERE emp_id=%s"
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (emp_id,))
            row = cur.fetchone()
            if row:
                return Employee(emp_id=row[0], name=row[1], role=row[2], salary=float(row[3]), email=row[4])
    return None

def list_employees_db() -> List[Employee]:
    sql = "SELECT emp_id, name, role, salary, email FROM employees ORDER BY emp_id"
    out: List[Employee] = []
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql)
            for row in cur.fetchall():
                out.append(Employee(emp_id=row[0], name=row[1], role=row[2], salary=float(row[3]), email=row[4]))
    return out

def update_employee_db(emp: Employee) -> Employee:
    sql = "UPDATE employees SET name=%s, role=%s, salary=%s, email=%s WHERE emp_id=%s"
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (emp.name, emp.role, emp.salary, emp.email, emp.emp_id))
            conn.commit()
    return emp

def delete_employee_db(emp_id: int) -> bool:
    sql = "DELETE FROM employees WHERE emp_id=%s"
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(sql, (emp_id,))
            conn.commit()
            return cur.rowcount > 0
