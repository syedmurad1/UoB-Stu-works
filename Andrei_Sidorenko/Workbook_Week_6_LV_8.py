# Task 2
numbers = [3, 7, 2, 9, 4, 1, 8]
numbers.append(5)
print(numbers)
numbers.remove(9)
print(numbers)
numbers.sort()
print(numbers)
numbers.reverse()
print(numbers)
numbers.insert(2, 6)
print(numbers)
print(numbers.index(4))


# Task 3
my_tuple = (15, "Python", 3.14, True, 42, False)
print(my_tuple.index("Python"))
print(my_tuple.count(True))
print(my_tuple[1:5])


# Task 4
student_marks = {
    "Alice": 78,
    "Ben": 65,
    "Chloe": 82,
    "Daniel": 54,
    "Emma": 91,
    "George": 47,
    "Hannah": 73,
    "Isaac": 68,
    "Jasmine": 88,
    "Kieran": 59,
    "Lily": 76,
    "Mohammed": 84,
    "Nina": 62,
    "Oliver": 70,
    "Priya": 95,
}
student_marks["Frank"] = 60
for name, mark in student_marks.items():
    print(name, mark)


# Task 5
fruits = ["apple", "banana"]
print(id(fruits))
fruits.append("cherry")
print(id(fruits), fruits)

greeting = "hello"
print(id(greeting))
greeting = greeting + " world"
print(id(greeting), greeting)

point = (3, 4)
try:
    point[0] = 10
except TypeError as error:
    print(error)

list_a = [1, 2, 3]
list_b = list_a
list_b.append(4)
print(list_a)


# Task 6
course_name = "Computer Science"


def show_course():
    module_code = "COMS10016"
    print(course_name, module_code)


show_course()
try:
    print(module_code)
except NameError as error:
    print(error)

counter = 0


def increment_local():
    counter = 100
    print(counter)


increment_local()
print(counter)


def increment_global():
    global counter
    counter += 1


increment_global()
print(counter)

