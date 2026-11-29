# Henesty G. De Guzman
# IV BSIT - A
# P6: Recursion Toolkit
# Date: November 21, 2026


# Function 1: Factorial
# Base case: If n is 0 or 1, it will return 1.
# Recursive call: It multiplies n by the factorial of n - 1.
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)


# Function 2: Fibonacci
# Base case: If n is 0, it returns 0. If n is 1, it returns 1.
# Recursive call: It adds the two previous Fibonacci numbers.
def fibonacci(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)


# Function 3: Sum of Numbers
# Base case: If nreaches 0, it returns 0 to stop the recursion.
# Recursive call: It adds number to the sum of the numbers before it.
def sum_numbers(n):
    if n == 0:
        return 0
    else:
        return n + sum_numbers(n - 1)


# Function 4: Search
# Base case: If the list is empty, it returns False because the target is not found.
# Recursive call: It removes the first item and searches the remaining list.
def search(items, target):
    if not items:
        return False
    elif items[0] == target:
        return True
    else:
        return search(items[1:], target)


# Main Menu
while True:
    print("\n========== RECURSION TOOLKIT ==========")
    print("1. Factorial")
    print("2. Fibonacci")
    print("3. Sum of Numbers")
    print("4. Search in List")
    print("5. Exit")

    choice = input("Enter your Recursion Number: ")

    if choice == "1":
        try:
            n = int(input("Enter a number: "))

            if n < 0:
                print("Please Enter a Non-Negative Number!")
            else:
                print(f"Factorial of {n}: {factorial(n)}")
        except ValueError:
            print("Invalid Input. Please Enter Integers Only!")

    elif choice == "2":
        try:
            n = int(input("Enter the number of terms: "))

            if n < 0:
                print("Please Enter a Non-Negative Number!")
            else:
                print("Fibonacci Sequence:")
                print([fibonacci(i) for i in range(n)])
                print(f"Fibonacci number at index {n}: {fibonacci(n)}")

        except ValueError:
            print("Invalid Input. Please Enter Integers Only!")

    elif choice == "3":
        try:
            n = int(input("Enter a number: "))

            if n < 0:
                print("Please Enter a Non-Negative Number!")
            else:
                print(f"Sum from 1 to {n}: {sum_numbers(n)}")

        except ValueError:
            print("Invalid Input. Please Enter Integers Only!")

    elif choice == "4":
        try:
            items = input("Enter numbers separated by spaces: ").split()
            items = [int(item) for item in items]

            target = int(input("Enter the number to search: "))

            if search(items, target):
                print(f"{target} is Found in the List!")
            else:
                print(f"{target} is Not Found in the List!")

        except ValueError:
            print("Invalid Input. Please Enter Numbers Only!")

    elif choice == "5":
        print("Exiting Recursion Toolkit. Goodbye!")
        break

    else:
        print("Invalid Choice! Please Try Again.")