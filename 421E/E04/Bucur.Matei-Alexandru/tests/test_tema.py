import gc
import io
import unittest
from contextlib import redirect_stdout

from config import DEPARTMENT, GRUPA, NR_MANAGERI, NR_TASKURI, X, Y
from problema1.employee import Employee
from problema1.manager import Manager
from problema1.main import creeaza_obiecte


class TestTema(unittest.TestCase):
    def test_parametri_student(self):
        self.assertEqual((X, Y, X % 6), (15, 5, 3))
        self.assertEqual((GRUPA, DEPARTMENT), ("421E", "E04_Bucur_Petrescu"))

    def test_mostenire_si_constructor(self):
        manager = Manager("Ana", 8000, {"Plan": "New"}, "Team Lead", "7_Test")
        self.assertIsInstance(manager, Employee)
        self.assertEqual(manager.name, "Ana")
        self.assertEqual(manager.salary, 8000)
        self.assertEqual(manager.position, "Team Lead")
        self.assertEqual(manager.department, "7_Test")
        self.assertEqual(manager.tasks, {"Plan": "New"})

    def test_manager_afiseaza_doar_cheile(self):
        manager = Manager("Ana", 8000, {"Plan": "New", "Raport": "Done"},
                          "Team Lead", "7_Test")
        iesire = io.StringIO()
        with redirect_stdout(iesire):
            manager.display_employee()
        self.assertEqual(iesire.getvalue(), "Plan\nRaport\n")

    def test_employee_pastreaza_afisarea(self):
        angajat = Employee("Alin", 5000)
        iesire = io.StringIO()
        with redirect_stdout(iesire):
            angajat.display_employee()
        self.assertEqual(iesire.getvalue(), "Name : Alin , Salary: 5000\n")

    def test_contoare_si_distrugere(self):
        gc.collect()
        total_initial = Employee.emp_count
        manageri_initial = Manager.mgr_count
        angajat = Employee("Alin", 5000)
        manager = Manager("Ana", 8000, {}, "Dev", "7_Test")
        self.assertEqual(angajat.emp_count, total_initial + 2)
        self.assertEqual(manager.emp_count, total_initial + 2)
        self.assertEqual(Manager.mgr_count, manageri_initial + 1)
        del angajat, manager
        gc.collect()
        self.assertEqual(Employee.emp_count, total_initial)
        # mgr_count numără creările, deci nu scade la distrugere.
        self.assertEqual(Manager.mgr_count, manageri_initial + 1)

    def test_taskurile_sunt_independente(self):
        sursa = {"Plan": "New"}
        primul = Manager("Ana", 8000, sursa, "Dev", "7_Test")
        al_doilea = Manager("Dan", 7000, sursa, "QA", "7_Test")
        primul.modify_task("Plan", "Done")
        self.assertEqual(primul.tasks["Plan"], "Done")
        self.assertEqual(al_doilea.tasks["Plan"], "New")
        self.assertEqual(sursa["Plan"], "New")

    def test_metode_mostenite(self):
        manager = Manager("Ana", 8000, {}, "Dev", "7_Test")
        manager.update_salary(9000)
        self.assertEqual(manager.salary, 9000)
        manager.modify_task("Plan")
        manager.modify_task("Raport", "Done")
        iesire = io.StringIO()
        with redirect_stdout(iesire):
            manager.display_task("New")
        self.assertEqual(iesire.getvalue(), "Taskuri cu statusul New\nPlan\n")

    def test_numar_obiecte_si_taskuri(self):
        angajati, manageri = creeaza_obiecte()
        self.assertEqual(len(angajati), 1)
        self.assertEqual(len(manageri), NR_MANAGERI)
        self.assertEqual(NR_MANAGERI, 1)
        self.assertEqual(NR_TASKURI, 1)  # interpretarea ceil(Y/6), documentată
        for manager in manageri:
            self.assertEqual(len(manager.tasks), NR_TASKURI)
            self.assertEqual(manager.name, "Bucur Matei-Alexandru")
            self.assertEqual(manager.department, DEPARTMENT)


if __name__ == "__main__":
    unittest.main()
