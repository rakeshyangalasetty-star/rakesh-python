# Q1. Create a class Student that:
# •Keeps track of the total number of students created.
# •Determines whether a student passed or failed based on a
# shared passing mark.•Provides a method to curve marks by
# increasing everyone’s marks by a percentage.
# •Has a utility to convert marks (0–100) into letter
# grades (A, B, C, etc.).
# Demonstrate:
# 1.Creating multiple students.
# 2.Applying a grading curve.
# 3.Displaying updated results with letter grades
# 
# class Student:
#     total_students=0
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
# 
# class Bank:
#     def __init__(self,name,acc):
#         self.name=name
#         self.acc=acc
#     def __hash__(self):
#         return hash(self.acc)
#     def __eg__(self,o2):
#         return self.acc==o2.acc
# b1=Bank("rakesh",123)
# b2=Bank("rakesh",124)
# k={b1,b2}
# print(b1==b2)
        
class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def __ne__(self,o2):
        return self.age!=o2.age
    def __gt__(self,o2):
        return self.age>o2.age
p1=Person("nakin",27)
p2=Person("babloo",23)
print(p1!=p2)
print(p1>p2)