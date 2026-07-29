
# def grey():
#     print("color")
# syra=grey
# syra()
#
# def outer():
#     mes='i ma the outer function'
#     def inner():
#         print(mes)
#     inner()
# # outer()
# def make_greeter():
#     def say_bye():
#         print("hii bhai")
#     return  say_bye
# my_func=make_greeter()
# my_func()
#
# def my_dec(func):
#     def wrapper(*args,**kwargs):
#         print("before")
#         result=func(*args,**kwargs)
#         print("After")
#         return result
#     return wrapper
# def add(a,b):
#     return a+b
# add=my_dec(add)
# print(add(3,4))


# class bus_ticket:
#     source="hyd"
#     dest="guntur"
#     total=0
#     def __init__(self,name,age):
#         self.name="name"
#         self.age="age"
#         bus_ticket.total+=1
# t1=bus_ticket("rakesh","23")
# print(t

#Q1. Create a class Student with instance attributes name and marks.
#Add an instance method is_passed() that returns True if marks > 40.
#Then create 2 student objects and print whether each has passed or failed.
    #
    #
    # class Student:
    #     def __init__(self,name,marks):
    #         self.name=name
    #         self.marks=marks
    #
    #     def is_passed(self):
    #        return self.marks>40
    #
    #
    # s1=Student("Rakesh",46)
    # s2=Student("Gopal",35)
    # print(s1.name,"passed" if s1.is_passed() else "failed")

# Q2. Create a class Employee with attributes name and company_name = "TechCorp".
# Add a class method change_company(cls, new_name) to update the company name for all employees.
# Demonstrate how this change affects all instances

# class Employee:
#     company_name="Techcorp"
#     def __init__(self,name):
#         self.name=name
#     @classmethod
#     def change_company(cls,new_name):
#         cls.company_name=new_name
#
# Employee.change_company("rccults")
#
# emp1=Employee("james")
# emp2=Employee("morle")
# print(emp1.name,"=",emp1.company_name)
# print(emp2.name,"=",emp2.company_name)

# Q3. Create a class MathOps with a static method is_even(num) that returns True if
# the number is even. Then call it both from the class and an instance.
#
# class Mathops:
#
#     @staticmethod
#     def is_even(num):
#         return num%2==0
# print(Mathops.is_even(19))
# obj=Mathops()
# print(obj.is_even(22))

# Q4. Create a class Car with:
# •	instance attribute mileage
# •	class attribute wheels = 4
# Add an instance method display_specs() that prints mileage and wheels.
# Then change wheels using a class method, and print again.

# class Car:
#     wheels=4
#     def __init__(self,mileage):
#         self.mileage=mileage
#
#     def display_specs(self):
#         print("Mileage:",self.mileage)
#         print("Wheels:", Car.wheels)
#
#     @classmethod
#     def change_wheels(cls,new_wheels):
#         cls.wheels=new_wheels
# car1 = Car(20)
# Car.change_wheels(5)
# print(Car.wheels)
# print(.mileage)

#
# Q5. Create a class Temperature with:
# • instance attribute celsius
# • a static method to_fahrenheit(celsius)
# • an instance method show_conversion(
# that uses the static method to print both values.

# class Temperature:
#     def __init__(self,celsius):
#         self.celsius = celsius
#
#     @staticmethod
#     def to_fahrenheit(celsius):
#         return celsius * 9/5 + 32
#
#     def show_conversation(self):
#         fahrenheit=Temperature.to_fahrenheit(self.celsius)
#         print("celsisu:",self.celsius)
#         print("fahrenheit:",fahrenheit)
#
# temp=Temperature(30)
# temp.show_conversation()
#

# Q1. Create a class Student with instance attributes name and
# marks.Add an instance method is_passed() that returns True if
# marks > 40.Then create 2 student objects and
# print whether each has passed or failed.


# Q2. Create a class Employee with attributes name and
# company_name = "TechCorp".Add a class method
# change_company(cls, new_name) to update the company name for all
# employees.Demonstrate how this change affects all instances.
#
# class Employee:
#     company_name="techcorp"
#     def __init__(self,name):
#         self.name=name
#
#     @classmethod
#     def change_company_name(cls,new_name):
#         cls.company_name=new_name
#
# emp1=Employee("Ravi")
# emp2=Employee("divya")
# print("before changing company name:")
# print(emp1.name,"-",emp1.company_name)
# print("After changing company name:")
# Employee.change_company_name("rakhaa")
# print(emp1.name,"-",emp1.company_name)
# print(emp2.name,"-",emp2.company_name)

# Q6. Create a class Book with:
# •	instance attributes title, author
# •	a class variable total_books
# •	a class method from_string(cls, book_str) that creates an
# object from "title-author" format
# •	a static method is_valid_title(title) that checks if title
# has at least 3 characters
# •	increment total_books for every book created
#
#
# class Book:
#     total_books=0
#     def __init__(self,title,author):
#         self.title=title
#         self.author=author
#         Book.total_books+=1
#     @classmethod
#     def from_string(cls,book_str):
#         title,author=book_str.split("-")
#         return cls(title,author)
#
#     @staticmethod
#     def is_valid_title(title):
#         return len(title)>=3
# if Book.is_valid_title("raghava")
#     book1=Book("raghava","ramu")
# else:
#     print("Invalid title for book")
# if book.is_valid_title("mohini")
#     book2=Book("mohini","raju")
# else:
#     print("Invalid title for book")
# Book_data="java-slice"
# title,author=Book_data.split("-")


# Q7. Create a class Employee with:
# •	instance attributes: name, base_salary
# •	class variable: bonus_rate = 0.1
# •instance method: final_salary() → base_salary + (base_salary
# × bonus_rate)•class method: update_bonus(cls, new_rate)
# → updates bonus for all employees•static method:
# is_valid_salary(sal) → checks if salary > 0
# Create two employees, show final salaries,
# update bonus rate, and show again.

# class Employee:
#     bonus_rate=0.1
#     def __init__(self,name,base_salary):
#         self.name=name
#         self.base_salary=base_salary
#     def final_salary(self):
#         return self.base_salary+(self.base_salary*Employee.bonus_rate)
#     @classmethod
#     def update_bonus(cls,new_rate):
#         cls.bonus_rate=new_rate
#     @staticmethod
#     def is_valid_salary(sal):
#         return sal>=0
# emp1=Employee("haty",56000)
#
# print("before salary:")
# print(emp1.name,emp1.final_salary())
# print("after bonus salary:")
# print(Employee.is_valid_salary(56000))


# Q8. Create a class Course with:
# •class variable total_students
# •instance variable student_name
# •instance method enroll() → increments total_students
# •class method show_total(cls) → prints total students
# •static method is_eligible(age) → returns True if age ≥ 18
# Demonstrate enrolling multiple students and show total count.
#
#
# class Course:
#     total_students=0
#     def __init__(self,student_name):
#         self.student_name=student_name
#     def enroll(self):
#         Course.total_students+=1
#         print(self.student_name,"has been enrolled")
#     @classmethod
#     def show_total(cls):
#         print("total students enrolled",cls.total_students)
#     @staticmethod
#     def is_eligible(age):
#         if age>=18:
#             return True
#         else:
#             return False
# student1=Course("rakhi")
# student2=Course("abhi")
# student1.enroll()
# student2.enroll()
# Course.show_total()
# print("rakhi eligible:",Course.is_eligible(33))
# print("abhi eligible:",Course.is_eligible(17))

# Q9. Create a class BankAccount with:
# •class variable bank_name
# •instance variables holder and balance
# •instance method deposit(amount)
# •class method change_bank_name(cls, new_name)
# •static method validate_amount(amount)
# → returns True if amount > 0
# Show transactions and how static + class methods work together.

#
# Q10. Create a class Student with:
# •class variable passing_marks = 40
# •instance attributes name, marks
# •instance method result() → prints pass/fail using
# class variable •class method update_passing_marks(cls,
# new_marks) •static method grade_category(marks)
# → returns "A", "B", "C" based on score ranges

# class Student:
#     passing_marks=40
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#     def result(self):
#         if self.marks>=Student.passing_marks:
#             print(self.name,"passed")
#         else:
#             print(self.name,"failed")
#     @classmethod
#     def update_passing_marks(cls,new_marks):
#         cls.passing_marks=new_marks
#         print("passing marks updated to:",cls.passing_marks)
#     @staticmethod
#     def grade_category(marks):
#         if marks>=80:
#             return"A"
#         elif marks>=60:
#             return"B"
#         elif marks>=40:
#             return"c"
#         else:
#             return"fail"
# student1=Student("harish",47)
# student2=Student("mani",37)
# student1.result()
# Student.update_passing_marks(50)
# print(student1.name,"=",student1.marks,"=",student1.grade_category(student1.marks))


