class Employee:
    def role(self):
        print("Employee")

class Developer(Employee):
    def role(self):
        print("Role: Developer")

class Tester(Employee):
    def role(self):
        print("Role: Tester")

class Manager(Employee):
    def role(self):
        print("Role: Manager")

employees = [Developer(), Tester(), Manager()]

for e in employees:
    e.role()