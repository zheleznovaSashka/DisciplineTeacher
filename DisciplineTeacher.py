from Teacher import Teacher


class DisciplineTeacher(Teacher):
    def __init__(self, name: str, education: str, experience: int,
                 discipline: str, job_title: str):
        super().__init__(name, education, experience)
        self._discipline = discipline
        self._job_title = job_title

    @property
    def discipline(self):
        return self._discipline

    @property
    def job_title(self):
        return self._job_title

    @job_title.setter
    def job_title(self, value: str):
        if value and isinstance(value, str):
            self._job_title = value
        else:
            print("Должность должна быть непустой строкой")

    def get_teacher_data(self) -> str:
        base = super().get_teacher_data()
        return f"{base}\nПредмет: {self._discipline}, должность: {self._job_title}"

    def add_mark(self, student_name: str, mark: int) -> str:
        return f"{self._name} поставил оценку {mark} студенту {student_name}\nПредмет: {self._discipline}"

    def remove_mark(self, student_name: str, mark: int) -> str:
        return f"{self._name} удалил оценку {mark} студенту {student_name}\nПредмет: {self._discipline}"

    def give_a_consultation(self, class_name: str) -> str:
        return f"{self._name} провел консультацию в классе {class_name}\nПредмет: {self._discipline}"