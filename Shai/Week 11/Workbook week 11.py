# 1. Calculating the sum of numbers from 1 to 10
sum = 0
for i in range(1, 11):
    sum += i
print(f"Sum of numbers from 1 to 10: {sum}")

# 2. Create password validation with while loop.
pasword = 1234
try_count = 0
while True:
    user_input = input("Enter password: ")
    if user_input == str(pasword):
        print("Access granted")
        break
    else:
        print("Incorrect password. Try again.")
        try_count += 1
        if try_count >= 5:
            print("Too many incorrect attempts. Access denied.")
            break

# 3. Calculate sum of all numbers from 1 to a given number.
n = int(input("Enter a number: "))
sum_n = 0
for i in range(1, n + 1):
    sum_n += i
print(f"Sum of numbers from 1 to {n}: {sum_n}")

#4. Write a Python program to display only those numbers from a list that satisfy the following 
#conditions
#The number must be divisible by five
#If the number is greater than 100, then skip it and move to the following number
#If the number is greater than 500, then stop the loop
numbers = [12, 75, 100, 150, 180, 145, 525, 50]
for number in numbers:
    if number > 500:
        break
    if number > 100:
        continue
    if number % 5 == 0:
        print(number)

# 5. Reverse an integer number
# number - 598762
number = 598762
reversed_number = 0
while number > 0:
    reversed_number = reversed_number * 10 + number % 10
    number //= 10
print(f"Reversed number: {reversed_number}")

# 6. Write a Python code to print the following number pattern using a while and for loop.
#*****
#****
#***
#**
#*

for i in range(5, 0, -1):
    print("*" * i)

i = 5
while i > 0:
    print("*" * i)
    i -= 1

# 7. Write a Python program to print the multiplication table of a given number. The user should 
#input the number, and the program should print the table from 1 to 15.
number = int(input("Enter a number to print its multiplication table: "))
for i in range(1, 16):
    print(f"{number} x {i} = {number * i}")


