class Teacher:
    def __init__(self, name: str, education: str, experience: int):
        self._name = name
        self._education = education
        self._experience = experience

    @property
    def name(self):
        return self._name

    @property
    def education(self):
        return self._education

    @property
    def experience(self):
        return self._experience

    @experience.setter
    def experience(self, value: int):
        if value >= 0:
            self._experience = value
        else:
            print("Опыт работы не может быть отрицательным")

    def get_teacher_data(self) -> str:
        return f"{self._name}, образование {self._education}, опыт работы {self._experience} года"

    def add_mark(self, student_name: str, mark: int) -> str:
        return f"{self._name} поставил оценку {mark} студенту {student_name}"

    def remove_mark(self, student_name: str, mark: int) -> str:
        return f"{self._name} удалил оценку {mark} студенту {student_name}"

    def give_a_consultation(self, class_name: str) -> str:
        return f"{self._name} провел консультацию в классе {class_name}"