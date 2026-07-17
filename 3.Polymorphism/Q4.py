class Animal:
    def make_sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    def make_sound(self):
        print("Dog says: Bark")

class Cat(Animal):
    def make_sound(self):
        print("Cat says: Meow")

class Lion(Animal):
    def make_sound(self):
        print("Lion roars")

animals = [Dog(), Cat(), Lion()]

for a in animals:
    a.make_sound()