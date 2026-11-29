
# ELEC 4 - Python Programming

## Student Information

- Name: Henesty G. De Guzman
- Section: IV-BSIT A
- Course: ELEC 4 - Python Programming

## About

This repository contains my Set 1 and Set 2 activities for our self-paced learning assignment in Python Programming. These activities helped me understand more about Python, especially functions, modules, lists, sets, exception handling, file handling, recursion, and object-oriented programming.

## Set 1 Activities

| Activity | Description |
| --- | --- |
| [P1 - Student Grade Calculator](set1/p1/) | Calculates student grades using functions. |
| [P2 - Custom Module](set1/p2/) | Uses a separate module for grade calculations. |
| [P3 - Student Record Manager](set1/p3/) | Manages student names using lists and sets. |
| [P4 - Safe Menu Program](set1/p4/) | Handles errors using exception handling. |

## Set 2 Activities

| Activity | Description |
| --- | --- |
| [P5 - Student Information File System](set2/p5/) | Manages and saves student records in a text file. |
| [P6 - Recursion Toolkit](set2/p6/) | Performs different operations using recursive functions. |
| [P7 - Student Management System with Classes](set2/p7/) | Manages student information using classes and objects. |
| [P8 - Inheritance and Polymorphism](set2/p8/) | Demonstrates inheritance and polymorphism using parent and child classes. |

## How to Run

Make sure Python 3 is installed on your computer. Open CMD or the terminal inside the repository folder and follow the commands for each activity.

---

# Set 1

## P1 - Student Grade Calculator

In this activity, I created a menu-driven program that calculates the average, highest grade, lowest grade, and pass or fail status of a student using functions.

### Commands

```cmd
python set1/p1/p1_grade_calculator.py
```

### Program Output

Passed Result

![Passed Result](set1/p1/screenshots/P1_Output_Passed.png)

Failed Result

![Failed Result](set1/p1/screenshots/P1_Output_Failed.png)

## P2 - Custom Module

In this activity, I separated the grade calculation functions into a module called student_utils.py and imported them into my main program. I learned how to create and use my own module so that I could reuse the functions.

### Commands

```cmd
python set1/p2/p2_main.py
```

### Program Output

Passed Result

![Passed Result](set1/p2/screenshots/P2_Output_Passed.png)

Failed Result

![Failed Result](set1/p2/screenshots/P2_Output_Failed.png)

## P3 - Student Record Manager

In this activity, I created a program that allows users to add, remove, search, and display student names. I used a list and a set to manage the names and prevent duplicate entries. I also learned the difference between lists and sets.

### Commands

```cmd
python set1/p3/p3_record_manager.py
```

### Program Output

Add Student

![Add Student](set1/p3/screenshots/Add_Student.png)

Display Students

![Display Students](set1/p3/screenshots/Display_Students.png)

Duplicate Prevention

![Duplicate Prevention](set1/p3/screenshots/Duplicate_Prevention.png)

Remove Student

![Remove Student](set1/p3/screenshots/Remove_Students.png)

Search Student

![Search Student](set1/p3/screenshots/Search_Students.png)

## P4 - Safe Menu Program

In this activity, I learned how to use exception handling to prevent the program from crashing when the user enters invalid input. I used try, except, else, and finally to handle invalid numbers, division by zero, and missing files.

### Commands

```cmd
cd set1\p4
python p4_exceptions.py
```

Use test.txt to test the file opening option.

After exiting the program, return to the repository folder using:

```cmd
cd ..\..
```

### Program Output

Division by Zero

![Division by Zero](set1/p4/screenshots/Division%20By%20Zero.png)

Invalid Menu Choice

![Invalid Menu Choice](set1/p4/screenshots/Invalid%20Menu%20Choice.png)

Invalid Number

![Invalid Number](set1/p4/screenshots/Invalid%20Number.png)

Missing File

![Missing File](set1/p4/screenshots/Missing%20File.png)

---

# Set 2

## P5 - Student Information File System

In this activity, I learned how to read and write data using a text file in Python. I created a program that allows users to add, display, search, and update student records.

I used students.txt to save the student information so that the records would still be available even after closing and reopening the program. I also used exception handling for invalid input and missing files.

### Commands

```cmd
cd set2\p5
python p5_file_system.py
```

The student records are saved in the students.txt file inside the activity folder.

After exiting the program, return to the repository folder using:

```cmd
cd ..\..
```

### Student Records File

[students.txt](set2/p5/students.txt)

### Program Output

Add Student Record

![Add Student Record](set2/p5/screenshots/Add_Record.png)

Display All Students

![Display All Students](set2/p5/screenshots/Display.png)

Search Student by ID

![Search Student](set2/p5/screenshots/Search%20Student.png)

Update Student Record

![Update Student Record](set2/p5/screenshots/Update%20Record.png)

Saved Student Records

![Saved Student Records](set2/p5/screenshots/Student_txt.png)

Reopening the Program with Saved Records

![Reopen Records](set2/p5/screenshots/Reopen_Records.png)

## P6 - Recursion Toolkit

In this activity, I learned how recursion works in Python. I created four recursive functions for finding the factorial, generating Fibonacci numbers, getting the sum of numbers, and searching for an item in a list.

I also learned the importance of having a base case to stop the recursive function and prevent it from calling itself continuously.

### Commands

```cmd
python set2/p6/p6_recursion.py
```

Choose an option from the menu and enter the required input.

### Program Output

Factorial

![Factorial](set2/p6/screenshots/Factorial.png)

Fibonacci

![Fibonacci](set2/p6/screenshots/Fibonacci.png)

Sum of Numbers

![Sum of Numbers](set2/p6/screenshots/Sum%20Numbers.png)

Recursive Search

![Recursive Search](set2/p6/screenshots/Search.png)

## P7 - Student Management System with Classes

In this activity, I learned how to use classes and objects in Python. I created three classes called Student, Subject, and Section to manage student information.

I used a private attribute for the student's grade and created methods to access and update it. I also added validation to prevent invalid grades and demonstrated how the three classes work together.

### Commands

```cmd
python set2/p7/p7_classes.py
```

### Program Output

Student Management System

![Student Management System](set2/p7/screenshots/P7_Output.png)

## P8 - Inheritance and Polymorphism

In this activity, I learned how inheritance and polymorphism work in Python. I created a parent class called Person and two child classes called Student and Teacher.

I used super() to access the attributes from the parent class. I also used method overriding so that each class could have its own introduction. This activity helped me understand how different objects can use the same method but produce different outputs.

### Commands

```cmd
python set2/p8/p8_inheritance.py
```

### Program Output

Inheritance and Polymorphism

![Inheritance and Polymorphism](set2/p8/screenshots/P8_Output.png)

---

## Reference

- [Bro Code - Python Full Course](https://www.youtube.com/watch?v=ix9cRaBkVe0)
