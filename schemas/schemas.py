from pydantic import BaseModel, Field


class StudentCreate(BaseModel):
    person_id: str = Field(min_length=3, max_length=20)
    first_name: str = Field(min_length=2, max_length=50)
    last_name: str = Field(min_length=2, max_length=50)
    student_number: str = Field(min_length=3, max_length=20)
    major: str = Field(min_length=2, max_length=80)


class StudentUpdate(BaseModel):
    first_name: str | None = Field(default=None, min_length=2, max_length=50)
    last_name: str | None = Field(default=None, min_length=2, max_length=50)
    student_number: str | None = Field(default=None, min_length=3, max_length=20)
    major: str | None = Field(default=None, min_length=2, max_length=80)


class StudentResponse(StudentCreate):
    selected_courses: list[str]


class ProfessorCreate(BaseModel):
    person_id: str = Field(min_length=3, max_length=20)
    first_name: str = Field(min_length=2, max_length=50)
    last_name: str = Field(min_length=2, max_length=50)
    personnel_code: str = Field(min_length=3, max_length=20)
    department: str = Field(min_length=2, max_length=80)


class ProfessorUpdate(BaseModel):
    first_name: str | None = Field(default=None, min_length=2, max_length=50)
    last_name: str | None = Field(default=None, min_length=2, max_length=50)
    personnel_code: str | None = Field(default=None, min_length=3, max_length=20)
    department: str | None = Field(default=None, min_length=2, max_length=80)


class ProfessorResponse(ProfessorCreate):
    courses: list[str]


class ManagerCreate(BaseModel):
    person_id: str = Field(min_length=3, max_length=20)
    first_name: str = Field(min_length=2, max_length=50)
    last_name: str = Field(min_length=2, max_length=50)
    personnel_code: str = Field(min_length=3, max_length=20)


class CourseCreate(BaseModel):
    title: str = Field(min_length=2, max_length=100)
    code: str = Field(min_length=2, max_length=20)
    unit: int = Field(ge=1, le=5)
    capacity: int = Field(ge=1, le=200)
    professor_code: str | None = None
    manager_code: str


class CourseUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=2, max_length=100)
    code: str | None = Field(default=None, min_length=2, max_length=20)
    unit: int | None = Field(default=None, ge=1, le=5)
    capacity: int | None = Field(default=None, ge=1, le=200)
    professor_code: str | None = None


class CourseResponse(BaseModel):
    course_id: int
    title: str
    code: str
    unit: int
    capacity: int
    professor_code: str | None
    students: list[str]


class SelectionCreate(BaseModel):
    student_number: str
    course_code: str


class MessageResponse(BaseModel):
    message: str

