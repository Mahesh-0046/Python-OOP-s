#Single inheritance
class Animal:
    def eat(self):
        print("Animal is eating")

class Dog(Animal):
    def bark(self):
        print("Dog is barking")

dog = Dog()

dog.eat()
dog.bark()



#Multiple inheritance
class Father:
    def father_skill(self):
        print("Driving")

class Mother:
    def mother_skill(self):
        print("Singing")

class Child(Father, Mother):
    pass

child1 = Child()

child1.father_skill()
child1.mother_skill()



#Multilevel inheritance
class Animal:
    def eat(self):
        print("Eating")

class Dog(Animal):
    def bark(self):
        print("Barking")

class Puppy(Dog):
    def play(self):
        print("Playing")

puppy1 = Puppy()

puppy1.eat()
puppy1.bark()
puppy1.play()



#Hierarchical inheritance
class Vehicle:
    def start(self):
        print("Vehical started")

class Car(Vehicle):
    def drive(self):
        print("Car is driving")

class Bike(Vehicle):
    def ride(self):
        print("Bike is riding")

car1 = Car()
bike1 = Bike()

car1.start()
car1.drive()
bike1.start()
bike1.ride()



#hybrid inheritance
class Person:
    def details(self):
        print("Person details")

class Student(Person):
    def study(self):
        print("Studying")

class Employee(Person):
    def work(self):
        print("Working")

class WorkingStudent(Student, Employee):
    pass

workingstudent1 = WorkingStudent()

workingstudent1.details()
workingstudent1.study()
workingstudent1.work()