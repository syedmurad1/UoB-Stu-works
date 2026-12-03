try:
    number = int(input("Enter a whole number:"))

    if number % 5 == 0 and number % 11 == 0:
        print(number, "is divisible by both 5 and 11")
    else:
        print(number, "is not divisible by both 5 and 11")
except ValueError:
    print("not a valid number")
