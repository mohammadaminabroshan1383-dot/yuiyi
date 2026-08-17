from models.person import Person


class Professor(Person):
    def __init__(self, person_id: str, first_name: str, last_name: str,
                 personnel_code: str, department: str):
        super().__init__(person_id, first_name, last_name)
        self.personnel_code = personnel_code
        self.department = department
        self.courses = []

    def assign_course(self, course_code: str) -> bool:
        if course_code in self.courses:
            return False
        self.courses.append(course_code)
        return True

    def get_courses(self) -> list[str]:
        return self.courses

    def to_dict(self) -> dict:
        data = super().to_dict()
        data.update({
            "personnel_code": self.personnel_code,
            "department": self.department,
            "courses": self.courses,
        })
        return data

