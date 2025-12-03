# Class & Object – Seedha matlab: Template aur Uska Duplicate
#  class Student:
#  def __init__(self,name,marks):
#     self.name = name
#     self.marks = marks

#  def show(self):
#        print(f"Name: {self.name}, Marks: {self.marks}")


# s1 = Student("Prashik", 90)
# s1.show()

# Encapsulation : # 1. Data Hiding

# class BankAccount:
#     def __init__(self):
#         self.__balance = 0  # Private variable, not accessible outside this class

#     def deposit(self, amount):
#         if amount > 0 and amount < 10000:
#             self.__balance += amount
#             print(f"Deposited: {amount}, New Balance: {self.__balance}")
#         else:
#             print("Invalid deposit amount (0-10000)")

#     def check_balance(self):
#         return self.__balance

# acc = BankAccount()
# acc.deposit(5000)
# print(f"Current Balance : {acc.check_balance()}")


#  Inheritance – Parent se property lena (jaise beta baap ki car chalata hai 🚗)

# class Animal:
#     def sound(self):
#         print("Animal making sound")

# class Dog(Animal):
#     def bark(self):
#         print("bhou bhou")

# d = Dog()
# d.sound()
# d.bark()

# Polymorphism – Ek hi naam, alag kaam

class Cat:
    def speak(self):
        print("Meow")

class Dog:
    def speak(self):
        print("Bhou bhou")

class Goat:
    def speak(self):
        print("mai mai")

# common function

def make_sound(animal):
        animal.speak

make_sound(Cat())
make_sound(Goat())