#Exercise 1 — Even or Odd

number = int(input("Enter a number: "))
if number % 2 ==0:
    print(f"{number} is an Even number.")
else:
    print(f"{number} is an Odd number.")    

#Exercise 2 — Positive, Negative or Zero

num = float(input("Enter a number: "))  
if num > 0:
    print(f"{num} is a positive number.")
elif num < 0 :
    print(f"{num} is a negative number.")
else:
    print(f"{num} is zero.")    

#Exercise 3 — Student Grading System

marks = float(input("Enter marks (0-100): "))

if marks < 0 or marks > 100:
    print("Invalid marks")

elif marks >= 90:
    print("Grade: A")

elif marks >= 75:
    print("Grade: B")

elif marks >= 60:
    print("Grade: C")

elif marks >= 40:
    print("Grade: D")

else:
    print("Grade: F")

#Exercise 4 — Largest of Three Numbers

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
num3 = float(input("Enter third number: "))
if num1 >= num2 and num1 >= num3:
    print(f"{num1} is the largest number.")
elif num2 >= num1 and num2 >= num3:
    print(f"{num2} is the largest number.")
else:
    print(f"{num3} is the largest number.") 

#Exercise 5 — Login System
username = input("Enter username: ")
password = input("Enter password: ")
if username == "admin" and password == "password123":
    print("Login successful!")
else:
    print("Invalid username or password. Please try again.")    

#Exercise 6 — Calculator with Conditions
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operator = input("Enter operator (+, -, *, /): ")

if operator == "+":
    print(f"Addition: {num1 + num2}")
elif operator == "-":
    print(f"Subtraction: {num1 - num2}")
elif operator == "*":
    print(f"Multiplication: {num1 * num2}")
elif operator == "/":
    if num2 != 0:
        print(f"Division: {num1 / num2}")
    else:
        print("Division: Cannot divide by zero!")
else:
    print("Invalid operator. Please use +, -, *, or /.")

#Exercise 7 — Leap Year Checker
year = int(input("Enter a year: "))
if year % 400 == 0:
    print(f"{year} is a leap year.")
elif year % 4 == 0 and year % 100 != 0:
    print(f"{year} is a leap year.")
else:
    print(f"{year} is not a leap year.")
