from sqlalchemy.orm import Session
import models, schemas

# CREATE
def create_employee(db: Session, emp: schemas.EmployeeCreate):
    new_emp = models.Employee(
        name=emp.name,
        email=emp.email,
        age=emp.age,
        emp_address=emp.emp_address,
        emp_phone_number=emp.emp_phone_number
    )
    db.add(new_emp)
    db.commit()
    db.refresh(new_emp)
    return new_emp

# READ ALL
def get_employees(db: Session):
    return db.query(models.Employee).all()

# READ ONE
def get_employee(db: Session, employee_id: int):
    return db.query(models.Employee).filter(models.Employee.id == employee_id).first()

# UPDATE
def update_employee(db: Session, employee_id: int, emp: schemas.EmployeeCreate):
    employee = db.query(models.Employee).filter(models.Employee.id == employee_id).first()
    if employee:
        employee.name = emp.name
        employee.email = emp.email
        employee.age = emp.age
        employee.emp_address = emp.emp_address
        employee.emp_phone_number = emp.emp_phone_number
        db.commit()
        db.refresh(employee)
    return employee

# DELETE
def delete_employee(db: Session, employee_id: int):
    employee = db.query(models.Employee).filter(models.Employee.id == employee_id).first()
    if employee:
        db.delete(employee)
        db.commit()
    return employee
