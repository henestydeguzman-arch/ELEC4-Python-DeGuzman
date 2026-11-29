
# Henesty G. De Guzman
# IV BSIT - A
# P8: Inheritance and Polymorphism
# Date: November 21, 2026


# Parent Class
class Person:
    def __init__(self, name ,age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f'Hi My Name is {self.name} and im {self.age} Years Old.')


# Child Class 1: Student
class Student(Person):
    def __init__(self, name, age, course, section):
        super().__init__(name, age)
        self.course = course
        self.section = section

    # Overriding the introduce() method
    def introduce(self):
        print(f"Hi! I am {self.name}, {self.age} years old.")
        print(f"I am a student taking {self.course} - {self.section}.")


# Child Class 2: Teacher
class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    # Overriding the introduce() method
    def introduce(self):
        print(f"Hello! I am {self.name}, {self.age} years old.")
        print(f"I am a teacher handling {self.subject}.")


# Getting student information
print("===== STUDENT INFORMATION =====")
student_name = input("Enter Student Name: ")
student_age = int(input("Enter Student Age: "))
student_course = input("Enter Course: ")
student_section = input("Enter Section: ")

student1 = Student(student_name, student_age, student_course, student_section)


# Getting teacher information
print("\n===== TEACHER INFORMATION =====")
teacher_name = input("Enter Teacher Name: ")
teacher_age = int(input("Enter Teacher Age: "))
teacher_subject = input("Enter Subject: ")

teacher1 = Teacher(teacher_name, teacher_age, teacher_subject)


# Demonstrating polymorphism
people = [student1, teacher1]

print("\n===== INTRODUCTIONS =====")

for person in people:
    person.introduce()
    print("------------------------")


# Explanation:
# Inheritance is demonstrated because Student and Teacher inherit common attributes
# such as name and age from the Person parent class using super().__init__().
# Each child class also has its own additional attributes.
# Polymorphism is demonstrated because both Student and Teacher have their own
# versions of the introduce() method.
# The program loops through a list of different objects and calls introduce(),
# allowing each object to display its own introduction.
