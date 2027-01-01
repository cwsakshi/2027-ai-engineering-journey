#Exercise 1 — Simple greeting

def greet_user(name):
    print(f"Hello {name}! Welcome to Python")

greet_user("Sakshi")

#Exercise 2 — Addition function

def add_numbers(a, b):
    return a + b

print(add_numbers(10,20))
print(add_numbers(88,23))
print(add_numbers(13,25))

#Exercise 3 — Even or odd

def check_even_odd(number):
    if number % 2 == 0:
        return "Number is Even"
    else :
        return "Number is Odd"

print(check_even_odd(40))

#Exercise 4 — Maximum of three numbers

def max_of_3(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

print(max_of_3(10, 10, 2))
print(max_of_3(5, 8, 8))
print(max_of_3(7, 7, 7))
print(max_of_3(2, 3, 7))

#Exercise 5 — Calculator
def calculator(a, b, operator):

    if operator == "+":
        return a + b

    elif operator == "-":
        return a - b

    elif operator == "*":
        return a * b

    elif operator == "/":
        if b == 0:
            return "Error: Division by zero is not allowed"
        return a / b

    else:
        return "Invalid operator"


print(calculator(10, 5, "+"))
print(calculator(10, 5, "-"))
print(calculator(10, 5, "*"))
print(calculator(10, 5, "/"))
print(calculator(10, 0, "/"))

#Exercise 6 — Default arguments

def final_price(amount, discount=10):
    discount_amount = amount * discount / 100
    final = amount - discount_amount
    return final 

print(final_price(1000))
print(final_price(1000, 20))
print(final_price(2000, 15))

#Exercise 7 — *args

def average(*args):

    if len(args) == 0:
        return "No numbers provided"

    total = sum(args)

    result = total / len(args)

    return result


print(average(10, 20, 30, 40))

#Exercise 8 — **kwargs

def student_details(**details):
    for key, value in details.items():
        print(key, ":", value)

student_details(
    name="Sakshi",
    age=21,
    branch="Textile",
    college="VJTI",
    cgpa = 9.5
)

#Exercise 9 — Lambda

square = lambda x : x * x
print(square(3))
cube = lambda x: x ** 3
print(cube(2))
large_num = lambda a, b : max(a,b)
print(large_num(8,9))

#Exercise 10 — Mini project: Student performance analyser

def student_analyser(name, marks):

    # Validate number of subjects
    if len(marks) != 5:
        return "Error: Enter marks for exactly 5 subjects."

    # Validate marks
    for mark in marks:
        if mark < 0 or mark > 100:
            return "Error: Marks must be between 0 and 100."

    # Calculate total
    total = sum(marks)

    # Calculate average
    average = total / len(marks)

    # Calculate percentage
    percentage = (total / 500) * 100

    # Determine grade
    if percentage >= 90:
        grade = "A"

    elif percentage >= 75:
        grade = "B"

    elif percentage >= 60:
        grade = "C"

    elif percentage >= 40:
        grade = "D"

    else:
        grade = "F"

    # Return results
    return {
        "name": name,
        "total": total,
        "average": average,
        "percentage": percentage,
        "grade": grade
    }


# Display student report
result = student_analyser("Sakshi", [85, 90, 78, 88, 92])


if isinstance(result, dict):

    print("\n===== STUDENT PERFORMANCE REPORT =====")

    print("Student Name:", result["name"])
    print("Total Marks:", result["total"], "/ 500")
    print("Average:", result["average"])
    print("Percentage:", result["percentage"], "%")
    print("Grade:", result["grade"])

else:
    print(result)






    




