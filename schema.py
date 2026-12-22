from pydantic import BaseModel
class Student_model(BaseModel):
    id:int
    name:str
    email:str
    mobile:int
    batch:str
class StudentUpdate(BaseModel):
    id: int
    name: str | None = None
    email: str | None = None
    mobile: int | None = None
    batch: str | None = None
class Employee_model(BaseModel):
    emp_id:int
    name:str
    department:str
    salary:int
    mob:str
class EmployeeUpdate(BaseModel):
    emp_id: int
    name: str | None = None
    department: str | None = None
    salary:int | None = None
    mob: str | None = None