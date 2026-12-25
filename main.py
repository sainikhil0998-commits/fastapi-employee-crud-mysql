from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session
from database import get_db
from models import Employee
from schemas import EmployeeRequest, EmployeeResponse

app = FastAPI()

@app.put('/update/{i}')
def update(i:int, emp:EmployeeRequest, db:Session=Depends(get_db)):
    existing_emp = db.query(Employee).filter(Employee.id==i).first()
    existing_emp.name = emp.name
    existing_emp.salary = emp.salary
    db.commit()
    return 'updated'
    
#delete record from database
@app.delete('/delete/{i}')
def delete(i:int, db:Session=Depends(get_db)):
    emp = db.query(Employee).filter(Employee.id==i).first()
    db.delete(emp)
    db.commit()
    return 'deleted'

#get record by id from database
@app.get('/get/{i}',response_model=EmployeeResponse)
def get(i:int, db:Session=Depends(get_db)):
    emp = db.query(Employee).filter(Employee.id==i).first()
    return emp

#get records by name from database
@app.get('/getbyname/{n}',response_model=list[EmployeeResponse])
def getbyname(n:str, db:Session=Depends(get_db)):
    emp = db.query(Employee).filter(Employee.name==n).all()
    return emp

#get all the records from database
@app.get('/getall',response_model=list[EmployeeResponse])
def getall(db:Session=Depends(get_db)):
    emp = db.query(Employee).all()
    return emp

#adding record to database
@app.post('/add')
def add(emp:EmployeeRequest,db:Session=Depends(get_db)):
    new_emp = Employee(id=emp.id, name=emp.name, salary=emp.salary)
    db.add(new_emp)
    db.commit()
    print(new_emp.id, new_emp.name, new_emp.salary)
    return 'added'


#add - predefined function to add data to database
#query - predefined function to retrieve data from database