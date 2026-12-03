try:
    units = float(input("Enter the number of units consumed: "))

    if units < 0:
        print("cannot be negative")
    else:
        if units <= 100:
            bill = units * 0.50
        elif units <= 200:
            bill = 100 * 0.50 + (units - 100) * 0.75
        elif units <= 300:
            bill = 100 * 0.50 + 100 * 0.75 + (units - 200) * 1.20
        else:
            bill = 100 * 0.50 + 100 * 0.75 + 100 * 1.20 + (units - 300) * 1.50

        print(f"Total bill: £{bill:.2f}")
except ValueError:
    print("That is not a valid number of units")
