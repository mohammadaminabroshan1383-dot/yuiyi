from models.person import Person


class Manager(Person):
    def __init__(self, person_id: str, first_name: str, last_name: str,
                 personnel_code: str):
        super().__init__(person_id, first_name, last_name)
        self.personnel_code = personnel_code

    def to_dict(self) -> dict:
        data = super().to_dict()
        data["personnel_code"] = self.personnel_code
        return data

