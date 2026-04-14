import unittest
from DisciplineTeacher import DisciplineTeacher


class TestDisciplineTeacher(unittest.TestCase):
    def setUp(self):
        self.teacher = DisciplineTeacher("Иван Петров", "БГПУ", 4, "Математика", "завуч")

    def test_attributes(self):
        self.assertEqual(self.teacher.discipline, "Математика")
        self.assertEqual(self.teacher.job_title, "завуч")

    def test_job_title_setter(self):
        self.teacher.job_title = "директор"
        self.assertEqual(self.teacher.job_title, "директор")

    def test_get_teacher_data(self):
        expected = ("Иван Петров, образование БГПУ, опыт работы 4 года\n"
                    "Предмет: Математика, должность: завуч")
        self.assertEqual(self.teacher.get_teacher_data(), expected)

    def test_add_mark(self):
        expected = ("Иван Петров поставил оценку 5 студенту Анна\n"
                    "Предмет: Математика")
        self.assertEqual(self.teacher.add_mark("Анна", 5), expected)

    def test_remove_mark(self):
        expected = ("Иван Петров удалил оценку 3 студенту Сергей\n"
                    "Предмет: Математика")
        self.assertEqual(self.teacher.remove_mark("Сергей", 3), expected)

    def test_give_a_consultation(self):
        expected = ("Иван Петров провел консультацию в классе 9А\n"
                    "Предмет: Математика")
        self.assertEqual(self.teacher.give_a_consultation("9А"), expected)


if __name__ == "__main__":
    unittest.main()