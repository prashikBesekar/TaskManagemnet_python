# class Animal:
#     def sound(self):
#         print("making sound")

# class Dog(Animal):
#     def bark(self):
#         print("bhow bhow")

# d = Dog()
# d.sound()
# d.bark()

class Cat:
    def speak(self):
        print("mow mow")

class Goat:
    def speak(self):
        print("mye mye")

def make_sound(animal):
    animal.speak

make_sound(Cat())
make_sound(Goat())