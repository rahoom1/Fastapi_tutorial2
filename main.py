from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Student(BaseModel):
    id: int
    name: str
    grade: int

students = [
        Student(id=1, name="karim ali", grade=5),
        Student(id=2, name="khadija ahmad", grade=3),
]

@app.get("/students/")
def read_students():
  return students 

@app.post("/students/")
def create_student(new_student: Student):
  students.append(new_student)
  return new_student

@app.put("/students/{student_id}")
def update_student(student_id: int, updated_student: Student):
  for index, student in enumerate(students):
      if student.id == student_id:
          students[index] = updated_student
          return updated_student
  return {"error": "Student not found"}

@app.delete("/students/{student_id}")
def delete_student(student_id: int):
  for index, student in enumerate(students):
      if student.id == student_id:
          deleted_student = students.pop(index)
          return deleted_student
  return {"error": "Student not found"}