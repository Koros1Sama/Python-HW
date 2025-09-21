# ===============================
# 1️⃣ Employee class with encapsulation
class Employee:
    def __init__(self, name, age, salary):
        self._salary = salary  # Protected field, accessible in child classes
        self.name = name
        self.age = age

    # Getter for salary
    @property
    def salary(self):
        return self._salary

    # Setter for salary
    @salary.setter
    def salary(self, value):
        if value >= 0:
            self._salary = value
        else:
            print("Salary cannot be negative!")

    def introduce(self):
        print(f"Hi, my name is {self.name}, age {self.age}, salary ${self._salary}")


# ===============================
# 2️⃣ Manager and Programmer without inheritance
class Manager:
    def __init__(self, name, age, salary, department):
        self._salary = salary
        self.name = name
        self.age = age
        self.department = department

    def introduce(self):
        print(f"Hi, my name is {self.name}, age {self.age}, salary ${self._salary}, department {self.department}")


class Programmer:
    def __init__(self, name, age, salary, language):
        self._salary = salary
        self.name = name
        self.age = age
        self.language = language

    def introduce(self):
        print(f"Hi, my name is {self.name}, age {self.age}, salary ${self._salary}, language {self.language}")


# ===============================
# 3️⃣ Manager and Programmer with inheritance
class Manager(Employee):
    def __init__(self, name, age, salary, department):
        super().__init__(name, age, salary)
        self.department = department

    def manage_team(self):
        print(f"{self.name} is managing the {self.department} department")


class Programmer(Employee):
    def __init__(self, name, age, salary, language):
        super().__init__(name, age, salary)
        self.language = language

    def write_code(self):
        print(f"{self.name} is writing code in {self.language}")


# ===============================
# 4️⃣ SeniorProgrammer class
class SeniorProgrammer(Programmer):
    def review_code(self):
        print(f"{self.name} is reviewing code in {self.language}")


# ===============================
# 5️⃣ MRO with same method name
class Employee:
    def __init__(self, name, age, salary):
        self._salary = salary
        self.name = name
        self.age = age

    def role_info(self):
        print(f"{self.name} is a general employee")


class Programmer(Employee):
    def __init__(self, name, age, salary, language):
        super().__init__(name, age, salary)
        self.language = language

    def role_info(self):
        print(f"{self.name} is a programmer")


class SeniorProgrammer(Programmer):
    def __init__(self, name, age, salary, language):
        super().__init__(name, age, salary, language)

    def role_info(self):
        print(f"{self.name} is a senior programmer")


senior = SeniorProgrammer("Fatima", 32, 6000, "Python")
senior.role_info()

print("\nMRO for SeniorProgrammer:")
for cls in SeniorProgrammer.mro():
    print(cls)


# ===============================
# 6️⃣ Designer class (standalone)
class Designer:
    def role_info(self):
        print("Designer works on UI/UX")


# ===============================
# 7️⃣ LeadProgrammer multiple inheritance
class LeadProgrammer(Programmer, Designer):
    def __init__(self, name, age, salary, language):
        Programmer.__init__(self, name, age, salary, language)

    def role_info(self):
        print(f"{self.name} is a lead programmer")


lead = LeadProgrammer("Sara", 30, 7000, "Python")
lead.role_info()

print("\nMRO for LeadProgrammer:")
for cls in LeadProgrammer.mro():
    print(cls)


# ===============================
# 8️⃣ TechLead multiple inheritance
class TechLead(Manager, Programmer):
    def __init__(self, name, age, salary, language):
        Manager.__init__(self, name, age, salary, "IT")
        Programmer.__init__(self, name, age, salary, language)

    def role_info(self):
        print(f"{self.name} is a tech lead")


tech = TechLead("Mohammed", 40, 8000, "Python")
tech.role_info()

print("\nMRO for TechLead:")
for cls in TechLead.mro():
    print(cls)