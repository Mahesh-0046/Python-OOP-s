#overriding
class Employee:
    def salary(self):
        print("Employee salary is 30000")

class Manager(Employee):
    def salary(self):
        print("Manager salary is 50000")

manager1 = Manager()

manager1.salary()



#super()
class Employee:
    def salary(self):
        print("Employee salary is 30000")

class Manager(Employee):
    def salary(self):
        super().salary()
        print("Manager salary is 50000")

manager1 = Manager()
manager1.salary()



#Constructor Inheritance with super()
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Student(Person):
    def __init__(self, name, age, marks):
        super().__init__(name, age)
        self.marks = marks

student1 = Student("Mahesh", 28, 95)
student2 = Student("Kohli", 39, 99)

print(student1.name)
print(student1.age)
print(student1.marks)

print(student2.name)
print(student2.age)
print(student2.marks)