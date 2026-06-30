from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field, EmailStr

app = FastAPI()

students_db = [
    {
        "full_name": "Nguyen Existing",
        "email": "existing@gmail.com",
        "age": 20,
        "course": "python",
        "phone": "0987654321"
    }
]

class StudentCreateSchema(BaseModel):
    full_name: str = Field(..., min_length=3)
    email: EmailStr
    age: int
    course: str
    phone: str

    @property
    def is_blank_name(self) -> bool:
        return not self.full_name.strip()

@app.post("/students", status_code=status.HTTP_201_CREATED)
def create_student(student_data: StudentCreateSchema):
    if student_data.is_blank_name:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Họ tên không được để trống"
        )

    for student in students_db:
        if student["email"] == student_data.email:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email đã tồn tại trong hệ thống"
            )

    new_student = student_data.model_dump()
    students_db.append(new_student)
    return new_student