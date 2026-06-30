"""
Câu hỏi 1: API đang mắc lỗi gì?
Trả lời: API chưa kiểm tra mã sản phẩm (code) có bị trùng hay không.
 Vì vậy, khi gửi sản phẩm có code đã tồn tại như SP001 hoặc SP002,
  hệ thống vẫn tạo thêm sản phẩm mới, dẫn đến dữ liệu bị trùng."""

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

enrollments = [
    {
        "id": 1,
        "student_id": "SV001",
        "course_id": 1
    },
    {
        "id": 2,
        "student_id": "SV002",
        "course_id": 1
    }
]

class EnrollmentCreate(BaseModel):
    student_id: str
    course_id: int


@app.post("/enrollments", status_code=status.HTTP_201_CREATED)
def create_enrollment(enrollment: EnrollmentCreate):

    # Kiểm tra đăng ký trùng
    for item in enrollments:
        if (
            item["student_id"] == enrollment.student_id
            and item["course_id"] == enrollment.course_id
        ):
            raise HTTPException(
                status_code=400,
                detail="Học viên đã đăng ký khóa học này"
            )

    # Thêm đăng ký mới
    new_enrollment = {
        "id": len(enrollments) + 1,
        "student_id": enrollment.student_id,
        "course_id": enrollment.course_id
    }

    enrollments.append(new_enrollment)

    return {
        "message": "Enroll successfully",
        "data": new_enrollment
    }