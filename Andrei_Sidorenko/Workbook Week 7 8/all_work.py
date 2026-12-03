import random
from datetime import date

# Task 1
print("My", "Name", "Is", "King", sep="$$")

# Task 2
name1, name2, name3 = input("Enter three Names: ").split()
print("Name1:", name1)
print("Name2:", name2)
print("Name3:", name3)

# Task 3
num = 5.26459884
print(round(num, 2))

# Task 4
year = 2023
quantity = 3
price = 450
print(f"I have bought {quantity} footballs for {price:.2f} £, in the year {year}.")

# Task 5
sentence = "I have bought 3 footballs for 450.00 £, in the year 2023."
print(sentence[0])

# Task 6
sentence2 = "I have bought 3 footballs."
print(len(sentence2))

# Task 7
print(date.today())

# Task 8
print(random.randint(1, 100))

# Task 9
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
print(random.randint(a, b))

# Task 10
x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
print("Sum:", x + y)