from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
students = [
    {"id": 1, "name": "Nguyen Van A"},
    {"id": 2, "name": "Tran Thi B"},
    {"id": 3, "name": "Le Van C"}
]
courses = [
    {"id": 1, "name": "FastAPI Basic", "capacity": 2},
    {"id": 2, "name": "Python OOP", "capacity": 2}
]
registrations = [
    {"id": 1, "student_id": 1, "course_id": 1},
    {"id": 2, "student_id": 2, "course_id": 1}
]
app = FastAPI()
class Students(BaseModel):
    student_id: int
    course_id: int

@app.post("/students",status_code=201)
def create_new_student(new_student:Students):
    check_id = [s for s in students if s['id'] == new_student.student_id]
    if not check_id:
        raise HTTPException(status_code=404, detail="Student does not exist")
    check_course = [c for c in courses if c['id'] == new_student.course_id]
    if not check_course:
        raise HTTPException(status_code=404, detail="Student does not exist")
    for r in registrations:
        if r['student_id'] == new_student.student_id and r['course_id'] == new_student.course_id:
            return {
                "detail": "Student already registered this course"
            }

    check_course_full = len([c for c in courses if c["course_id"] == new_student.course_id])
    if check_course_full >= check_course[0]['capacity']:
        return{
                "detail": "Course is full"
        }

    register_student = {
        "id":len(registrations) + 1,
        "student_id":new_student.student_id,
        "course_id":new_student.course_id
    }
    registrations.append(register_student)
    return {
        "message": "Register successfully",
        "data": register_student
        }

#  1. INPUT (Request Body):
# JSON gồm 2 trường số nguyên: student_id (ID sinh viên) và course_id (ID khóa học).
# 2. OUTPUT KHI THÀNH CÔNG (Status 201 Created):
# JSON gồm thông báo thành công và object dữ liệu mới kèm mã ID tự tăng.
# 3. OUTPUT KHI THẤT BẠI (Status 400 Bad Request / 404 Not Found):
# JSON chứa thông tin chi tiết lỗi hệ thống phát hiện.
