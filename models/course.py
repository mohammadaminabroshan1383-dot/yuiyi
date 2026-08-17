class Course:
    def __init__(self, course_id: int, title: str, code: str, unit: int,
                 capacity: int, professor_code: str | None = None):
        self.course_id = course_id
        self.title = title
        self.code = code
        self.unit = unit
        self.capacity = capacity
        self.professor_code = professor_code
        self.students = []

    def is_full(self) -> bool:
        return len(self.students) >= self.capacity

    def add_student(self, student_number: str) -> bool:
        if student_number in self.students or self.is_full():
            return False
        self.students.append(student_number)
        return True

    def remove_student(self, student_number: str) -> bool:
        if student_number not in self.students:
            return False
        self.students.remove(student_number)
        return True

    def assign_professor(self, personnel_code: str):
        self.professor_code = personnel_code

    def to_dict(self) -> dict:
        return {
            "course_id": self.course_id,
            "title": self.title,
            "code": self.code,
            "unit": self.unit,
            "capacity": self.capacity,
            "professor_code": self.professor_code,
            "students": self.students,
        }

