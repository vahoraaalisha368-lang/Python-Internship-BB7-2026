class Employee:
    def calculate_salary(self):
        return 30000


class Developer(Employee):
    def calculate_salary(self):
        return super().calculate_salary() + 10000


class Designer(Employee):
    def calculate_salary(self):
        return super().calculate_salary() + 5000


d1 = Developer()
d2 = Designer()

print("Developer Salary:", d1.calculate_salary())
print("Designer Salary:", d2.calculate_salary())