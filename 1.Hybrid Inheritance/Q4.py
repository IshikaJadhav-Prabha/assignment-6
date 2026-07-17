class Person:
    def __init__(self, name):
        self.name = name

class Doctor(Person):
    def treat(self):
        print(self.name, "is treating patients.")

class Nurse(Person):
    def assist(self):
        print(self.name, "is assisting doctors.")

class HeadNurse(Nurse):
    def supervise(self):
        print(self.name, "is supervising all nurses.")

hn = HeadNurse("Priya")

hn.assist()
hn.supervise()