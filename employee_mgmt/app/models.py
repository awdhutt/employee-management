from typing import Optional

class Employee:
    """
    Class = blueprint for creating objects (employees).
    Attributes hold data; methods define behavior.
    """
    def __init__(self, emp_id: int, name: str, role: str, salary: float, email: Optional[str] = None):
        self.emp_id = emp_id
        self.name = name
        self.role = role
        self.salary = salary
        self.email = email

    def give_raise(self, percent: float):
        """Increase salary by percent (basic arithmetic + validation)."""
        if percent < 0:
            raise ValueError("Percent cannot be negative")
        self.salary = self.salary * (1 + percent / 100.0)

    def __repr__(self):
        return f"Employee(emp_id={self.emp_id}, name='{self.name}', role='{self.role}', salary={self.salary}, email={self.email})"
