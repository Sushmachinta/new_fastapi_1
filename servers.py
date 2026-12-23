# from fastapi import FastAPI
# from data import students_data
# from schema import Student_model, StudentUpdate
# app=FastAPI()
# @app.get("/students/")
# def get_students():
#     return {"data":students_data}

# @app.get("/students/{id}")
# def get_id(id:int):
#     for stu in students_data:
#         if stu["id"]==id:
#             return stu

# @app.post("/add_student/")
# def add_student(stu_data:Student_model):
#     students_data.append(stu_data)
#     return {"new_data":stu_data}

# @app.put("/update_student/")
# def update_stu(new_data: Student_model):

#     new_data = dict(new_data)

#     for stu in students_data:
#         if stu["id"] == new_data["id"]:
#             stu["name"] = new_data["name"]
#             stu["email"] = new_data["email"]
#             stu["mobile"] = new_data["mobile"]
#             stu["batch"] = new_data["batch"]

#             return {"msg": "Student updated successfully"}

#     return {"msg": "Student not found"}

# @app.patch("/update_student_name/")
# def update_stu_name(new_data: StudentUpdate):
#     new_data = dict(new_data)

#     for stu in students_data:
#         if stu["id"] == new_data["id"]:
#             stu["name"] = new_data["name"]
#             return {"msg": "Student name updated successfully"}

#     return {"msg": "Student not found"}

# @app.delete("/delete_student/{id}")
# def delete_stu(id:int): 
#     for stu in students_data:
#         if stu["id"]==id:
#             students_data.pop(students_data.index(stu))
#             return {"msg":"Student deleted successfully"}
#     return {"msg":"Student not found"}


# from fastapi import FastAPI
# from db import connection
# from schema import Employee_model, EmployeeUpdate
# app = FastAPI()
# @app.get("/")
# def default():
#     return {"msg":"Hello World"}

# # get
# @app.get("/all_employees/")
# def all_emp():
#     cursor = connection.cursor()
#     cursor.execute("SELECT * FROM employees")
#     data = cursor.fetchall()
#     cursor.close()
#     return {"employees": data}
# # post
# @app.post("/add_emp/")
# def add_employee(emp:Employee_model):
#     emp=dict(emp)
#     cursor = connection.cursor()
#     cursor.execute("insert into employees values (%s,%s,%s,%s,%s)",[emp["emp_id"],emp["name"],emp["department"],emp["salary"],emp["mob"]])
#     connection.commit()
#     cursor.close()
#     return {"msg":"Employee added successfully", "data":emp}
# # update
# @app.patch("/update_emp/")
# def update_emp(emp: EmployeeUpdate):
#     emp = dict(emp)
#     cursor = connection.cursor()
#     for key, value in emp.items():
#         if key == "emp_id":
#             continue
#         if value is not None:
#             cursor.execute(
#                 f"UPDATE employees SET {key}=%s WHERE emp_id=%s",
#                 (value, emp["emp_id"])
#             )
#     connection.commit()
#     cursor.close()
#     return {"msg": "Employee updated successfully"}

# # delete
# @app.delete("/delete_emp/{mob}")
# def delete_emp(mob:str):
#     cursor=connection.cursor()
#     cursor.execute("delete from employees where mob=%s",[mob])
#     connection.commit()
#     cursor.close()
#     return {"msg":"msg deleted "}



from fastapi import FastAPI
from db import connection
from schema import Employee_model, EmployeeUpdate

app = FastAPI()

@app.get("/")
def default():
    return {"msg": "Hello World"}


# GET
@app.get("/all_employees/")
def all_emp():
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM employees")
    data = cursor.fetchall()
    cursor.close()
    return {"employees": data}


# POST
@app.post("/add_emp/")
def add_employee(emp: Employee_model):
    emp = dict(emp)
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO employees VALUES (%s,%s,%s,%s,%s)",
        [emp["emp_id"], emp["name"], emp["department"],
         emp["salary"], emp["mob"]]
    )

    connection.commit()
    cursor.close()

    return {"msg": "Employee added successfully", "data": emp}


# PATCH
@app.patch("/update_emp/")
def update_emp(emp: EmployeeUpdate):
    emp = dict(emp)
    cursor = connection.cursor()

    for key, value in emp.items():
        if key == "emp_id":
            continue

        if value is not None:
            cursor.execute(
                f"UPDATE employees SET {key}=%s WHERE emp_id=%s",
                (value, emp["emp_id"])
            )

    connection.commit()
    cursor.close()

    return {"msg": "Employee updated successfully"}


# DELETE
@app.delete("/delete_emp/{mob}")
def delete_emp(mob: str):
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM employees WHERE mob=%s",
        (mob,)
    )

    connection.commit()
    cursor.close()

    return {"msg": "Employee deleted successfully"}
