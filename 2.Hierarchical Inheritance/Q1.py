class Animal:
    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    def sound(self):
        print("Dog says: Bark")

class Cat(Animal):
    def sound(self):
        print("Cat says: Meow")

class Cow(Animal):
    def sound(self):
        print("Cow says: Moo")

d = Dog()
c = Cat()
cw = Cow()

d.sound()
c.sound()
cw.sound()