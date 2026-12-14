from config import (
    NUME_FAMILIE, PRENUME, X, Y, NR_MANAGERI, NR_TASKURI, DEPARTMENT,
)
from problema1.employee import Employee
from problema1.manager import Manager


def creeaza_obiecte():
    # Exemplul de Employee din fișierul primit.
    angajati = [Employee("Alin", 5000)]
    manageri = []

    for i in range(NR_MANAGERI):
        taskuri = {}
        for j in range(NR_TASKURI):
            taskuri[f"Planificare_{i + 1}_{j + 1}"] = "New"

        manager = Manager(
            name=f"{NUME_FAMILIE} {PRENUME}",
            salary=8000,
            task=taskuri,
            position="Team Lead",
            department=DEPARTMENT,
        )
        manageri.append(manager)

    return angajati, manageri


def main():
    print(f"X = {X}, Y = {Y}, X % 6 = {X % 6}")
    print(f"Manageri: {NR_MANAGERI}. Taskuri pentru fiecare manager: {NR_TASKURI}.")
    print("Pentru Y/6 folosim rotunjirea în sus.")
    angajati, manageri = creeaza_obiecte()

    print("\nEmployee.display_employee():")
    for angajat in angajati:
        angajat.display_employee()

    print("\nManager.display_employee() — numai cheile taskurilor:")
    for manager in manageri:
        manager.display_employee()

    # Ambele instanțe citesc același atribut de clasă moștenit.
    print("\nemp_count prin Employee:", angajati[0].emp_count)
    print("emp_count prin Manager:", manageri[0].emp_count)
    print("mgr_count:", Manager.mgr_count)
    return angajati, manageri


if __name__ == "__main__":
    main()
