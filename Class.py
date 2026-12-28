class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(self.name)
        print(self.age)

student1 = Student("Mahesh", 30)
student2 = Student("Rahul", 31)

student1.display()
student2.display()




class BankAccount:

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def show_balance(self):
        print("Owner:", self.owner)
        print("Current Balance:", self.balance)

customer1 = BankAccount("Mahesh", 5000)

customer1.deposit(2000)

customer1.show_balance()




class Student:
    def __init__(self, name,age, marks):
        self.name = name
        self.age = age
        self.marks = marks

    def display_details(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Marks: {self.marks}")

    def is_pass(self):
        if self.marks >= 40:
            return "Pass"
        else:
            return "Fail"

student1 = Student("Mahesh", 26, 49)
student2 = Student("Krishna", 28, 39)
student3 = Student("Rahul", 27, 96)

student1.display_details()
print(student1.is_pass())
student2.display_details()
print(student2.is_pass())
student3.display_details()
print(student3.is_pass())
