# from fastapi import FastAPI
# from data import students_data
# from schema import Student_model
# app=FastAPI()
# @app.get("/welcome/")
# def home():
#     # return {"message": "Hello, World!"}
#     # return {"message": "Hello!"}  no change in the server to change that we have to stop the server and start it again
#     return {"message": "Hello world"}  # when user giving input it sjould change without stopping the server to ddo that we use --reload
# @app.get("/")
# def home():
#     return {"message": "Hello"} 

# # @app.get("/students/")
# # def get_students():
# #     return {"data":students_data}

# # @app.get("/students/{stu_id}")
# # def get_id(stu_id:int):
# #     for student in students_data:
# #         if student["id"]==stu_id:
# #             return ({"data":stu_id})
# # @app.get("/students/")
# # def get_students(id:int|None):
# #     return {"data":id}

# # endpoints
# @app.get("/")
# def default():
#     return {"msg":"server running"}
# @app.get("/students/")
# def all_students():
#     return {"data":students_data}

# # post  postman
# @app.post("/add_student/")
# def add_student(stu_data:Student_model):
#     students_data.append(stu_data)
#     return {"new_data":stu_data}

# @app.delete("/delete_student/{id}")
# def delete_stu(id:int):
#     for stu in students_data:
#         if stu["id"]==id:
#             students_data.pop(students_data.index(stu))
#     return {"msg":"students_data deleted"}

# @app.patch("/update_student/")
# def update_stu(new_data:Student_model):
#     new_data=dict(new_data)
#     for stu in students_data:
#         if stu["id"]==new_data["id"]:
#             stu["name"]=new_data["name"]
#     return {"msg":"students_data updated"}