class Employee:
    def __init__(self, name):
        self.name = name

class Developer(Employee):
    def coding(self):
        print(self.name, "is writing Python code.")

class Manager(Employee):
    def manage_team(self):
        print(self.name, "is managing the development team.")

class TechLead(Developer, Manager):
    def display(self):
        print("Tech Lead:", self.name)

obj = TechLead("Rahul")

obj.display()
obj.coding()
obj.manage_team()
