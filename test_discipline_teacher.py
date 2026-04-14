import pytest
from Teacher import Teacher
from DisciplineTeacher import DisciplineTeacher


class TestTeacher:
    """Тесты для родительского класса Teacher (нужны для 100% покрытия)"""

    @pytest.fixture
    def teacher(self):
        return Teacher("Иван Петров", "БГПУ", 4)

    def test_teacher_attributes(self, teacher):
        assert teacher.name == "Иван Петров"
        assert teacher.education == "БГПУ"
        assert teacher.experience == 4

    def test_experience_setter_positive(self, teacher):
        teacher.experience = 10
        assert teacher.experience == 10

    def test_experience_setter_negative(self, teacher, capsys):
        teacher.experience = -5
        captured = capsys.readouterr()
        assert "Опыт работы не может быть отрицательным" in captured.out
        assert teacher.experience == 4

    def test_get_teacher_data(self, teacher):
        expected = "Иван Петров, образование БГПУ, опыт работы 4 года"
        assert teacher.get_teacher_data() == expected

    def test_add_mark(self, teacher):
        expected = "Иван Петров поставил оценку 5 студенту Анна"
        assert teacher.add_mark("Анна", 5) == expected

    def test_remove_mark(self, teacher):
        expected = "Иван Петров удалил оценку 3 студенту Сергей"
        assert teacher.remove_mark("Сергей", 3) == expected

    def test_give_a_consultation(self, teacher):
        expected = "Иван Петров провел консультацию в классе 9А"
        assert teacher.give_a_consultation("9А") == expected


class TestDisciplineTeacher:
    """Тесты для класса DisciplineTeacher"""

    @pytest.fixture
    def disc_teacher(self):
        return DisciplineTeacher("Иван Петров", "БГПУ", 4, "Математика", "завуч")

    def test_attributes(self, disc_teacher):
        assert disc_teacher.discipline == "Математика"
        assert disc_teacher.job_title == "завуч"

    def test_job_title_setter(self, disc_teacher):
        disc_teacher.job_title = "директор"
        assert disc_teacher.job_title == "директор"

    def test_job_title_setter_invalid(self, disc_teacher, capsys):
        disc_teacher.job_title = ""
        captured = capsys.readouterr()
        assert "Должность должна быть непустой строкой" in captured.out
        assert disc_teacher.job_title == "завуч"

    def test_get_teacher_data(self, disc_teacher):
        expected = ("Иван Петров, образование БГПУ, опыт работы 4 года\n"
                    "Предмет: Математика, должность: завуч")
        assert disc_teacher.get_teacher_data() == expected

    def test_add_mark(self, disc_teacher):
        expected = ("Иван Петров поставил оценку 5 студенту Анна\n"
                    "Предмет: Математика")
        assert disc_teacher.add_mark("Анна", 5) == expected

    def test_remove_mark(self, disc_teacher):
        expected = ("Иван Петров удалил оценку 3 студенту Сергей\n"
                    "Предмет: Математика")
        assert disc_teacher.remove_mark("Сергей", 3) == expected

    def test_give_a_consultation(self, disc_teacher):
        expected = ("Иван Петров провел консультацию в классе 9А\n"
                    "Предмет: Математика")
        assert disc_teacher.give_a_consultation("9А") == expected