from problema1.employee import Employee


class Manager(Employee):
    """Manager moștenește atributele și metodele clasei Employee."""

    mgr_count = 0  # numărul total de manageri creați

    def __init__(self, name, salary, task, position, department):
        super().__init__(name, salary)
        # Fiecare manager primește propriul dicționar de taskuri.
        self.tasks = dict(task)
        self.position = position
        self.department = department
        Manager.mgr_count += 1

    def display_employee(self):
        # Matei-Alexandru are 15 caractere. Pentru restul 3 afișăm cheile.
        for task_name in self.tasks.keys():
            print(task_name)
