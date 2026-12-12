class LoggableMixin:
    def log(self, message):
        class_name = self.__class__.__name__
        print(f"[INFO] {class_name}: {message}")

class Employee(LoggableMixin):
    def __init__(self, name, salary):
        self.name = name
        self._salary = salary

emp = Employee("Manager", 50000)
emp.log("Сотрудник создан")