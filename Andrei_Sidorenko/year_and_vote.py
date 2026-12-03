import calendar

try:
    year = int(input("enter year:"))
    
    if calendar.isleap(year):
        print(f"{year} leap")
    else:
        print(f"{year} not leap.")

except ValueError:
    print("error")
