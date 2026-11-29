
# Henesty G. De Guzman
# IV BSIT - A
# P7: Student Management System with Classes
# Date: November 21, 2026


# Class 1: Student
class Student:
    # Constructor for initializing student information
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.__grade = grade  # Private attribute

    # Method for displaying student information
    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Grade: {self.__grade}")

    # Method for reading the student's grade
    def get_grade(self):
        return self.__grade

    # Method for updating the student's grade
    def set_grade(self, new_grade):
        if 0 <= new_grade <= 100:
            self.__grade = new_grade
            print("Grade updated successfully!")
        else:
            print("Invalid grade! Grade must be between 0 and 100.")


# Class 2: Subject
class Subject:
    # Constructor for initializing subject information
    def __init__(self, subject_name):
        self.subject_name = subject_name

    # Method for displaying the subject
    def display_subject(self):
        print(f"Subject: {self.subject_name}")


# Class 3: Section
class Section:
    # Constructor for initializing section information
    def __init__(self, section_name):
        self.section_name = section_name
        self.students = []  # List for storing student objects

    # Method for adding a student to the section
    def add_student(self, student):
        self.students.append(student)

    # Method for listing all students in the section
    def list_students(self):
        print(f"\nSection: {self.section_name}")
        print("==============================")

        for student in self.students:
            student.display_info()
            print("------------------------------")


# Ask for section details
section_name = input("Enter Section Name: ")
section1 = Section(section_name)

# Ask for subject details
subject_name = input("Enter Subject Name: ")
subject1 = Subject(subject_name)

# Create three student objects using user input
for i in range(3):
    print(f"\nEnter Details for Student {i + 1}")

    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    grade = float(input("Enter Grade (0-100): "))

    student = Student(name, age, grade)
    section1.add_student(student)


# Update one student's grade
print("\n===== UPDATE STUDENT GRADE =====")

student_number = int(input("Which student number do you want to update (1-3)? "))

if 1 <= student_number <= 3:
    new_grade = float(input("Enter New Grade (0-100): "))
    section1.students[student_number - 1].set_grade(new_grade)
else:
    print("Invalid student number!")


# This part will Display Studentd and Subject
print("\n===== STUDENT MANAGEMENT SYSTEM =====")
subject1.display_subject()
section1.list_students()
