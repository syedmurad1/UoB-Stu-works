try:
    mark=float(input("Enter the student mark 0-100:"))
    if mark<0 or mark>100:
        print("The mark must be between 0-100")
    elif mark>=70:
        print("1st")
    elif mark>=60:
        print("2.1")
    elif mark>=50:
        print("2.2")
    elif mark>=40:
        print("3rd")
    else:
        print("F")
except ValueError:
    print("Not a valid mark")
