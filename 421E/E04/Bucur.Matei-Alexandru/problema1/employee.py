class Employee:
    """Clasa de bază, adaptată din employee.py primit cu tema."""

    # Am uniformizat empCount / emp_count din fișierul original.
    emp_count = 0

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        self.tasks = {}  # dicționar: numele taskului -> status
        Employee.emp_count += 1

    def display_emp_count(self):
        print(f"Total number of employee(s) is {Employee.emp_count}")

    def display_employee(self):
        print("Name :", self.name, ", Salary:", self.salary)

    def __del__(self):
        # Păstrăm comportamentul original: numărul instanțelor existente.
        Employee.emp_count -= 1

    def update_salary(self, new_salary):
        self.salary = new_salary

    def modify_task(self, task_name, status="New"):
        # Adaugă un task nou sau modifică statusul unuia existent.
        self.tasks[task_name] = status

    def display_task(self, status):
        print(f"Taskuri cu statusul {status}")
        for name in self.tasks:
            if self.tasks[name] == status:
                print(name)


# Exemplul inițial nu se execută automat la importul clasei.
if __name__ == "__main__":
    emp1 = Employee("Alin", 5000)
    emp1.display_employee()
    emp1.display_emp_count()
