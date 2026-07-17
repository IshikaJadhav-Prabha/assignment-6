class Vehicle:
    def start(self):
        print("Vehicle Started")

class Car(Vehicle):
    def drive(self):
        print("Car is Driving")

class Bike(Vehicle):
    def ride(self):
        print("Bike is Riding")

class ElectricCar(Car):
    def charge(self):
        print("Electric Car Charging")

class SportsElectricCar(ElectricCar):
    def turbo(self):
        print("Turbo Mode Activated")

obj = SportsElectricCar()

obj.start()
obj.drive()
obj.charge()
obj.turbo()