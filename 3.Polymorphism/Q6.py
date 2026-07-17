class Vehicle:
    def start(self):
        print("Vehicle Started")

class Car(Vehicle):
    def start(self):
        print("Car Started")

class Bike(Vehicle):
    def start(self):
        print("Bike Started")

class Bus(Vehicle):
    def start(self):
        print("Bus Started")

vehicles = [Car(), Bike(), Bus()]

for v in vehicles:
    v.start()