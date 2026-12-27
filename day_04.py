
#Exercise 1: print numbers
for i in range(1, 101):
    print(i)

#Exercise 2 — Sum of natural numbers
n = int(input("Enter the number of terms: "))
total = 0 
for i in range(1, n + 1):
    total += i
print(f"Sum: {total}")

#Exercise 3 — Multiplication table
n = int(input("Enter a number: "))
for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")

#Exercise 4 — Factorial of a number
n = int(input("Enter a number: "))
if n < 0:
    print("Factorial is not defined for negative numbers.")
else:
    factorial = 1
    for i in range(1, n+1):
        factorial *= i
    print(f"The factorial of {n} is: {factorial}")



#Exercise 5 — Count digits
n = abs(int(input("Enter a number: ")))
count = 0
if n == 0:
    count = 1
else:
    while n != 0:
        n //= 10
        count += 1
print(f"The number of the digits is: {count}")

#Exercise 6 — Reverse a number

n = int(input("Enter a number: "))
sign = -1 if n < 0 else 1
n = abs(n)
reverse = 0
while n != 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n //= 10

print("Reversed number:", sign * reverse)


#Exercise 7 — Even numbers

for i in range(1, 51):
    if i % 2 == 0:
        print(i)

#Exercise 8 — Prime number checker
n = int(input("Enter a number: "))
if n > 1:
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            print(f"{n} is not a prime number.")
            break
    else:
        print(f"{n} is a prime number.")
else:
    print(f"{n} is not a prime number.")


#Exercise 9 — Break and continue

for i in range(1, 20):
    if i % 3 == 0:
        continue
    if i == 17:
        break
    print(i)

#Exercise 10 — Pattern printing
for i in range(1, 6):
    for j in range(1, i + 1):
        print("*", end="")
    print()