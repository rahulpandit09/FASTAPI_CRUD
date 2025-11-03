from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
import models, schemas
from database import engine, SessionLocal

models.Base.metadata.create_all(bind=engine)
app = FastAPI()

# Dependency for database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


#  Create (Add Employee)
@app.post("/employees/", response_model=schemas.Employee)
def create_employee(emp: schemas.EmployeeCreate, db: Session = Depends(get_db)):
    new_emp = models.Employee(**emp.dict())
    db.add(new_emp)
    db.commit()
    db.refresh(new_emp)
    return new_emp


#  Read (Get All Employees) with Filters
@app.get("/employees/", response_model=list[schemas.Employee])
def get_employees(
    db: Session = Depends(get_db),
    name: str = Query(None), 
):
    query = db.query(models.Employee)
    if name:
        query = query.filter(models.Employee.name.ilike(f"%{name}%"))
    
    return query.all()


#  Read (Single Employee by ID)
@app.get("/employees/{emp_id}", response_model=schemas.Employee)
def get_employee(emp_id: int, db: Session = Depends(get_db)):
    emp = db.query(models.Employee).filter(models.Employee.id == emp_id).first()
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")
    return emp


# Update Employee
@app.put("/employees/{emp_id}", response_model=schemas.Employee)
def update_employee(emp_id: int, updated_data: schemas.EmployeeCreate, db: Session = Depends(get_db)):
    emp = db.query(models.Employee).filter(models.Employee.id == emp_id).first()
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")

    for key, value in updated_data.dict().items():
        setattr(emp, key, value)

    db.commit()
    db.refresh(emp)
    return emp


#  Delete Employee
@app.delete("/employees/{emp_id}")
def delete_employee(emp_id: int, db: Session = Depends(get_db)):
    emp = db.query(models.Employee).filter(models.Employee.id == emp_id).first()
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")

    db.delete(emp)
    db.commit()
    return {"message": f"Employee with ID {emp_id} deleted successfully"}
