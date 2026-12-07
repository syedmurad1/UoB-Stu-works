

#1 print 7 natuaral numbers using while loop
num = 1
while num < 8:
    print(num)
    num += 1
#For loops
#1. Print 7 natuaral numbers using for loop
num2 = 1
for num2 in range(1,8):
    print(num2)
    num2 += 1

#Write a Python code to print the following number pattern using a while loop.
symbol1 = "*"
while symbol1 != "******":
    print(symbol1)
    symbol1 += "*"

#Write a Python code to print the following number pattern using a for loop
symbol2 = "*"
for m in range(0, 6, +1):
    print("*" * m)


#Lesson exercise: Week 11 
#1. Calculating the sum of numbers from 1 to 10 
num3 = 1
total = 0
for num3 in range(1,11):
    total += num3
    num3 += 1
print(total)

#2. Create password validation with while loop. 
password = "me123"
name = input("Please enter your username: ")
print("Welcome back, " + name )
user_pass = input("Please enter the password: ")
while password:
    if user_pass == password:
        print("Password validation!")
        break
    else:
        print("Incorrect password! Try again!")
        user_pass = input("Please enter the password: ")
        if user_pass == password:
            print("Password validation!")
            break
        else:
            continue

#3. Calculate sum of all numbers from 1 to a given number. 
num4 = int(input("Please enter a number: "))
total_2 = 1
num5 = num4 + 1
for num4 in range(num5):
    total_2 += num4
    num4 += 1
print(total_2)

#4. Write a Python program to display only those numbers from a list that satisfy the following conditions 
    #The number must be divisible by five 
    #If the number is greater than 100, then skip it and move to the following number 
    #If the number is greater than 500, then stop the loop 
    #numbers = [12, 75, 100, 150, 180, 145, 525, 50] 


#5. Reverse an integer number; number - 598762 
number = 598762
rev = 0
while number > 0:
    d = number % 10
    rev = rev * 10 + d
    number //= 10
print(rev)


#6. Write a Python code to print the following number pattern using a while and for loop. 
    #***** 
    #**** 
    #*** 
    #** 
    #*  
symbol = "*****"
while symbol != "":
  print(symbol)
  symbol = symbol[:-1]

for i in range(5, 0, -1):
  print("*" * i)


#7. Write a Python program to print the multiplication table of a given number. The user should 
    #input the number, and the program should print the table from 1 to 15. 
num7 = int(input("Please enter a number: "))
for table in range(1,16):
    total_3 = num7 * table
    print(table,"*",num7,"=", total_3)

