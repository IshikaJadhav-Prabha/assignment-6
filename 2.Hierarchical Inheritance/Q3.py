class Employee:
    def work(self):
        print("Employee is working")

class Developer(Employee):
    def work(self):
        print("Developer writes code.")

class Tester(Employee):
    def work(self):
        print("Tester tests the software.")

class Designer(Employee):
    def work(self):
        print("Designer creates UI/UX designs.")

d = Developer()
t = Tester()
ds = Designer()

d.work()
t.work()
ds.work()