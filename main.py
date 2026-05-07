class Teacher:
    def __init__(self, name, subject, salary):
        self.name = name
        self._subject = subject
        self.__salary = salary
        self.hours = 0

    def teach(self, hours):
        self.hours = hours

    def increase_salary(self, x):
        self.__salary += x

    def info(self):
        print(f"Teaching {self.hours} hours")
        print(f"Salary:{self.__salary}")


t1 = Teacher("Ali", "Math", 1000)
t1.teach(2)
t1.increase_salary(200)
t1.info()
