from models.person import Person


class Student(Person):
    def __init__(self, person_id: str, first_name: str, last_name: str,
                 student_number: str, major: str):
        super().__init__(person_id, first_name, last_name)
        self.student_number = student_number
        self.major = major
        self.selected_courses = []

    def select_course(self, course_code: str) -> bool:
        if course_code in self.selected_courses:
            return False
        self.selected_courses.append(course_code)
        return True

    def drop_course(self, course_code: str) -> bool:
        if course_code not in self.selected_courses:
            return False
        self.selected_courses.remove(course_code)
        return True

    def get_courses(self) -> list[str]:
        return self.selected_courses

    def to_dict(self) -> dict:
        data = super().to_dict()
        data.update({
            "student_number": self.student_number,
            "major": self.major,
            "selected_courses": self.selected_courses,
        })
        return data

