from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from exceptions.custom_exceptions import CourseSelectionException
from schemas.schemas import (
    CourseCreate, CourseResponse, CourseUpdate, ManagerCreate, MessageResponse,
    ProfessorCreate, ProfessorResponse, ProfessorUpdate, SelectionCreate,
    StudentCreate, StudentResponse, StudentUpdate,
)
from services import system_service as service


app = FastAPI(
    title="سامانه انتخاب واحد دانشگاه",
    description="نسخه یکپارچه بدون Router",
    version="1.0.0",
)


@app.exception_handler(CourseSelectionException)
async def custom_exception_handler(request: Request, exc: CourseSelectionException):
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.message})


@app.get("/")
def home():
    return {"message": "سامانه انتخاب واحد آماده است"}


@app.post("/students", response_model=StudentResponse, status_code=201)
def create_student(payload: StudentCreate):
    return service.create_student(payload)


@app.get("/students", response_model=list[StudentResponse])
def get_students(major: str | None = None):
    items = service.data["students"]
    return items if major is None else [item for item in items if item["major"] == major]


@app.get("/students/{student_number}", response_model=StudentResponse)
def get_student(student_number: str):
    item = service._find(service.data["students"], "student_number", student_number)
    if not item:
        raise CourseSelectionException("دانشجو پیدا نشد", 404)
    return item


@app.put("/students/{student_number}", response_model=StudentResponse)
def update_student(student_number: str, payload: StudentUpdate):
    return service.update_student(student_number, payload)


@app.delete("/students/{student_number}", response_model=MessageResponse)
def delete_student(student_number: str):
    service.delete_student(student_number)
    return {"message": "دانشجو با موفقیت حذف شد"}


@app.post("/professors", response_model=ProfessorResponse, status_code=201)
def create_professor(payload: ProfessorCreate):
    return service.create_professor(payload)


@app.get("/professors", response_model=list[ProfessorResponse])
def get_professors():
    return service.data["professors"]


@app.get("/professors/{personnel_code}", response_model=ProfessorResponse)
def get_professor(personnel_code: str):
    item = service._find(service.data["professors"], "personnel_code", personnel_code)
    if not item:
        raise CourseSelectionException("استاد پیدا نشد", 404)
    return item


@app.put("/professors/{personnel_code}", response_model=ProfessorResponse)
def update_professor(personnel_code: str, payload: ProfessorUpdate):
    return service.update_professor(personnel_code, payload)


@app.delete("/professors/{personnel_code}", response_model=MessageResponse)
def delete_professor(personnel_code: str):
    service.delete_professor(personnel_code)
    return {"message": "استاد با موفقیت حذف شد"}


@app.post("/managers", status_code=201)
def create_manager(payload: ManagerCreate):
    return service.create_manager(payload)


@app.get("/managers")
def get_managers():
    return service.data["managers"]


@app.post("/courses", response_model=CourseResponse, status_code=201)
def create_course(payload: CourseCreate):
    return service.create_course(payload)


@app.get("/courses", response_model=list[CourseResponse])
def get_courses(available_only: bool = False):
    items = service.data["courses"]
    if available_only:
        return [item for item in items if len(item["students"]) < item["capacity"]]
    return items


@app.get("/courses/{course_code}", response_model=CourseResponse)
def get_course(course_code: str):
    item = service._find(service.data["courses"], "code", course_code)
    if not item:
        raise CourseSelectionException("درس پیدا نشد", 404)
    return item


@app.put("/courses/{course_code}", response_model=CourseResponse)
def update_course(course_code: str, payload: CourseUpdate):
    return service.update_course(course_code, payload)


@app.delete("/courses/{course_code}", response_model=MessageResponse)
def delete_course(course_code: str):
    service.delete_course(course_code)
    return {"message": "درس با موفقیت حذف شد"}


@app.post("/selections", status_code=201)
def select_course(payload: SelectionCreate):
    return service.select_course(payload.student_number, payload.course_code)


@app.delete("/selections")
def drop_course(payload: SelectionCreate):
    return service.drop_course(payload.student_number, payload.course_code)


@app.get("/students/{student_number}/courses")
def get_student_courses(student_number: str):
    student = service._find(service.data["students"], "student_number", student_number)
    if not student:
        raise CourseSelectionException("دانشجو پیدا نشد", 404)
    return [
        course for course in service.data["courses"]
        if course["code"] in student["selected_courses"]
    ]

