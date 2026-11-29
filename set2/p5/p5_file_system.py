# Henesty G. De Guzman
# IV BSIT - A
# P5: Student Information File System
# Date: November 21, 2026

students = []
def load_students():
    try:
        file_name = 'students.txt'

        with open(file_name, 'r') as file:
            content = file.readlines()
            
            for line in content:
                record = line.strip().split(',')
                students.append(record)

    except FileNotFoundError:
            print('File Not Found!')

def save_student():

    with open('students.txt', 'w') as file:
         for record in students:
              record_text= ",".join(record)
              file.write(record_text + '\n')
                
        
def add_student():

    while True:

        studentID = input('Enter Student ID (Exit to Quit): ')

        if studentID.lower() == 'exit':
            break

        studentName = input('Enter Full Name (Exit to Quit): ')
        studentSection = input('Enter Course/Section (Exit to Quit): ')

        if studentName.lower() == 'exit':
            break
        if studentSection.lower() == 'exit':
            break

        if studentID == '' or studentName == '' or studentSection == '':
            print('Error: Please Fill Up All Fields!')
            continue

        while True:
            average_input = input('Enter General Average (Exit to Quit): ')

            if average_input.lower() == 'exit':
                return

            try:
                studentGenAvg = float(average_input)
                break
            except ValueError:
                print("Invalid Input. Please Enter Numbers Only!")

        found = False

        for record in students:
            if record[0].lower() == studentID.lower():
                found = True
                break

        if found:
            print('Student is Already Exist in Records')
        else:
            record = [studentID, studentName, studentSection, str(studentGenAvg)]
            students.append(record)
            save_student()
            print('Student Records Successfully Added!')

def search_studentID():
   
        student_search = input('Search Student ID(Exit to Quit): ')
        if student_search.lower() == 'exit':
            return

        found = False
        for record in students:
            if record[0].lower() == student_search.lower():
                print('Student Found.')
                print('=======STUDENT RECORD=======')
                print(f'Student ID: {record[0]}')
                print(f'Full Name: {record[1]}')
                print(f'Course/Section: {record[2]}')
                print(f'Genereal Average: {record[3]}')
                print('=============================')
                found = True
                break
        if found == False:
            print(f'Student Name {student_search} is Not Found!')


def update_student():
    student_search = input('Enter Student ID to Update (Exit to Quit): ')

    if student_search.lower() == 'exit':
        return

    found = False

    for record in students:
        if record[0].lower() == student_search.lower():
            found = True

            print('Student Found.')
            print('\n====== STUDENT RECORD======')
            print(f'Student ID: {record[0]}')
            print(f'Full Name: {record[1]}')
            print(f'Course/Section: {record[2]}')
            print(f'General Average: {record[3]}')

            newName = input('Enter New Full Name: ')
            newSection = input('Enter New Course/Section: ')

            try:
                newAvg = float(input('Enter New General Average: '))
            except ValueError:
                print('Invalid Input. Please Enter Numbers Only!')
                return

            if newName == '' or newSection == '':
                print('Error: Please Fill Up All Fields!')
                return

            record[1] = newName
            record[2] = newSection
            record[3] = str(newAvg)

            save_student()

            print('Student Record Successfully Updated!')
            break

    if not found:
        print('Student ID Not Found!')


def display_students():

    print('======STUDENT RECORDS======')

    if not students:
        print('No Student Records Found!')
        return

    for record in students:
        print(f'Student ID: {record[0]}')
        print(f'Full Name: {record[1]}')
        print(f'Course/Section: {record[2]}')
        print(f'General Average: {record[3]}')
        print('============================')
   
load_students()

while True: 
    print("\n=====STUDENT RECORD MANAGER=====")
    print("1. Add Student")
    print("2. Display All")
    print("3. Search Student ID")
    print("4. Update Student")
    print("5. Exit")

    menu = input("Enter Menu Number: ")

    if menu == "1":
        add_student()
    elif menu == "2":
        display_students()
    elif menu == "3":
        search_studentID()
    elif menu == "4":
        update_student()
    elif menu == "5":
        print("Exit Student Record Manager! BYE")
        break
    else:
        print("Invalid! Please Try Again!")


