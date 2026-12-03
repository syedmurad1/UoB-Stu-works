# Workbook Week 11 - Introduction to loops

# ---------- 1. Sum of numbers from 1 to 10 ----------
print("--- Task 1: Sum of numbers from 1 to 10 ---")
total = 0
for i in range(1, 11):
    total += i
print("Sum:", total)

# ---------- 2. Password validation with while loop ----------
print("\n--- Task 2: Password validation ---")
correct_password = "Python123"
password = input("Enter the password: ")
while password != correct_password:
    print("Wrong password, try again.")
    password = input("Enter the password: ")
print("Access granted!")

# ---------- 3. Sum of all numbers from 1 to a given number ----------
print("\n--- Task 3: Sum from 1 to n ---")
n = int(input("Enter a number: "))
total = 0
for i in range(1, n + 1):
    total += i
print(f"Sum of numbers from 1 to {n}: {total}")

# ---------- 4. Filter numbers with continue / break ----------
print("\n--- Task 4: Filter a list ---")
numbers = [12, 75, 100, 150, 180, 145, 525, 50]
for num in numbers:
    if num > 500:       # stop the loop
        break
    if num > 100:       # skip this number
        continue
    if num % 5 == 0:    # divisible by five
        print(num)

# ---------- 5. Reverse an integer number ----------
print("\n--- Task 5: Reverse a number ---")
number = 598762
original = number
reversed_number = 0
while number > 0:
    digit = number % 10
    reversed_number = reversed_number * 10 + digit
    number //= 10
print(f"Original: {original}, Reversed: {reversed_number}")

# ---------- 6. Star pattern using while and for loop ----------
print("\n--- Task 6: Pattern (for loop) ---")
for i in range(5, 0, -1):
    print("*" * i)

print("\n--- Task 6: Pattern (while loop) ---")
rows = 5
while rows > 0:
    print("*" * rows)
    rows -= 1

# ---------- 7. Multiplication table from 1 to 15 ----------
print("\n--- Task 7: Multiplication table ---")
num = int(input("Enter a number: "))
for i in range(1, 16):
    print(f"{num} x {i} = {num * i}")
