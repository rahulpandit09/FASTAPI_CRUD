from pydantic import BaseModel

class EmployeeBase(BaseModel):
    name: str
    email: str
    age: int
    emp_address: str
    emp_phone_number: str

class EmployeeCreate(EmployeeBase):
    pass

class Employee(EmployeeBase):
    id: int

    class Config:
        orm_mode = True
