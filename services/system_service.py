from data.storage import load_all, save_all
from exceptions.custom_exceptions import CourseSelectionException
from models.course import Course
from models.manager import Manager
from models.professor import Professor
from models.student import Student


data = load_all()


def _find(items: list[dict], key: str, value):
    return next((item for item in items if item[key] == value), None)


def create_student(payload):
    if _find(data["students"], "student_number", payload.student_number):
        raise CourseSelectionException("شماره دانشجویی قبلاً ثبت شده است")
    student = Student(**payload.model_dump())
    data["students"].append(student.to_dict())
    save_all(data)
    return student.to_dict()


def update_student(number: str, payload):
    student = _find(data["students"], "student_number", number)
    if not student:
        raise CourseSelectionException("دانشجو پیدا نشد", 404)
    changes = payload.model_dump(exclude_none=True)
    new_number = changes.get("student_number")
    if new_number and new_number != number and _find(data["students"], "student_number", new_number):
        raise CourseSelectionException("شماره دانشجویی تکراری است")
    student.update(changes)
    if new_number and new_number != number:
        for course in data["courses"]:
            if number in course["students"]:
                index = course["students"].index(number)
                course["students"][index] = new_number
    save_all(data)
    return student


def delete_student(number: str):
    student = _find(data["students"], "student_number", number)
    if not student:
        raise CourseSelectionException("دانشجو پیدا نشد", 404)
    for course in data["courses"]:
        if number in course["students"]:
            course["students"].remove(number)
    data["students"].remove(student)
    save_all(data)


def create_professor(payload):
    if _find(data["professors"], "personnel_code", payload.personnel_code):
        raise CourseSelectionException("شماره استادی قبلاً ثبت شده است")
    professor = Professor(**payload.model_dump())
    data["professors"].append(professor.to_dict())
    save_all(data)
    return professor.to_dict()


def update_professor(code: str, payload):
    professor = _find(data["professors"], "personnel_code", code)
    if not professor:
        raise CourseSelectionException("استاد پیدا نشد", 404)
    changes = payload.model_dump(exclude_none=True)
    new_code = changes.get("personnel_code")
    if new_code and new_code != code and _find(data["professors"], "personnel_code", new_code):
        raise CourseSelectionException("شماره استادی تکراری است")
    professor.update(changes)
    if new_code and new_code != code:
        for course in data["courses"]:
            if course["professor_code"] == code:
                course["professor_code"] = new_code
    save_all(data)
    return professor


def delete_professor(code: str):
    professor = _find(data["professors"], "personnel_code", code)
    if not professor:
        raise CourseSelectionException("استاد پیدا نشد", 404)
    for course in data["courses"]:
        if course["professor_code"] == code:
            course["professor_code"] = None
    data["professors"].remove(professor)
    save_all(data)


def create_manager(payload):
    if _find(data["managers"], "personnel_code", payload.personnel_code):
        raise CourseSelectionException("شماره مدیر قبلاً ثبت شده است")
    manager = Manager(**payload.model_dump())
    data["managers"].append(manager.to_dict())
    save_all(data)
    return manager.to_dict()


def create_course(payload):
    if not _find(data["managers"], "personnel_code", payload.manager_code):
        raise CourseSelectionException("مدیر پیدا نشد", 404)
    if payload.professor_code and not _find(data["professors"], "personnel_code", payload.professor_code):
        raise CourseSelectionException("استاد پیدا نشد", 404)
    if _find(data["courses"], "code", payload.code):
        raise CourseSelectionException("کد درس قبلاً ثبت شده است")
    next_id = max((item["course_id"] for item in data["courses"]), default=0) + 1
    values = payload.model_dump(exclude={"manager_code"})
    course = Course(course_id=next_id, **values)
    data["courses"].append(course.to_dict())
    if payload.professor_code:
        professor = _find(data["professors"], "personnel_code", payload.professor_code)
        if payload.code not in professor["courses"]:
            professor["courses"].append(payload.code)
    save_all(data)
    return course.to_dict()


def update_course(code: str, payload):
    course = _find(data["courses"], "code", code)
    if not course:
        raise CourseSelectionException("درس پیدا نشد", 404)
    changes = payload.model_dump(exclude_none=True)
    old_professor_code = course["professor_code"]
    if "capacity" in changes and changes["capacity"] < len(course["students"]):
        raise CourseSelectionException("ظرفیت نمی‌تواند کمتر از تعداد ثبت‌نام‌ها باشد")
    new_code = changes.get("code")
    if new_code and new_code != code and _find(data["courses"], "code", new_code):
        raise CourseSelectionException("کد درس تکراری است")
    requested_professor = changes.get("professor_code", course["professor_code"])
    if requested_professor and not _find(data["professors"], "personnel_code", requested_professor):
        raise CourseSelectionException("استاد جدید پیدا نشد", 404)
    course.update(changes)
    new_professor_code = course["professor_code"]
    if new_professor_code != old_professor_code:
        old_professor = _find(data["professors"], "personnel_code", old_professor_code)
        new_professor = _find(data["professors"], "personnel_code", new_professor_code)
        if old_professor and code in old_professor["courses"]:
            old_professor["courses"].remove(code)
        if new_professor and course["code"] not in new_professor["courses"]:
            new_professor["courses"].append(course["code"])
    if new_code and new_code != code:
        for student in data["students"]:
            if code in student["selected_courses"]:
                index = student["selected_courses"].index(code)
                student["selected_courses"][index] = new_code
        for professor in data["professors"]:
            if code in professor["courses"]:
                index = professor["courses"].index(code)
                professor["courses"][index] = new_code
    save_all(data)
    return course


def delete_course(code: str):
    course = _find(data["courses"], "code", code)
    if not course:
        raise CourseSelectionException("درس پیدا نشد", 404)
    for student in data["students"]:
        if code in student["selected_courses"]:
            student["selected_courses"].remove(code)
    for professor in data["professors"]:
        if code in professor["courses"]:
            professor["courses"].remove(code)
    data["courses"].remove(course)
    save_all(data)


def select_course(student_number: str, course_code: str):
    student = _find(data["students"], "student_number", student_number)
    course = _find(data["courses"], "code", course_code)
    if not student:
        raise CourseSelectionException("دانشجو پیدا نشد", 404)
    if not course:
        raise CourseSelectionException("درس پیدا نشد", 404)
    if course_code in student["selected_courses"]:
        raise CourseSelectionException("درس قبلاً انتخاب شده است")
    if len(course["students"]) >= course["capacity"]:
        raise CourseSelectionException("ظرفیت درس تکمیل است")
    student["selected_courses"].append(course_code)
    course["students"].append(student_number)
    save_all(data)
    return {"student": student, "course": course}


def drop_course(student_number: str, course_code: str):
    student = _find(data["students"], "student_number", student_number)
    course = _find(data["courses"], "code", course_code)
    if not student:
        raise CourseSelectionException("دانشجو پیدا نشد", 404)
    if not course:
        raise CourseSelectionException("درس پیدا نشد", 404)
    if course_code not in student["selected_courses"]:
        raise CourseSelectionException("دانشجو این درس را انتخاب نکرده است")
    student["selected_courses"].remove(course_code)
    course["students"].remove(student_number)
    save_all(data)
    return {"student": student, "course": course}
