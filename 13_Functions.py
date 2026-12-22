# # Functions 
# # inbuilt >> print, len, type
# # userdefined

print("Hello world")

# # functions >> block of code that performs some specific computations, it keeps your code neat and clean, organize, reusable

int (2.23)

import math as m
m.ceil(6.5)

m.floor(3.5)

# # syntax of function
#
# # def func ():
# #   do something
# #   do something
# #   return

print("Welcome to class Ayush")
print("Welcome to class Ankit")
print("Welcome to class Aman")

def greet(n):
    print("Welcome to class", n)
    
greet("Ayush")
greet("Ankit")
greet("Aman")

def func():
    print("This is my first function")
    
func()

func() + "in python"

print ("this is my first class" + " in python")

type(func())

def func():
    return "This is my first class"

func() + " in python"

type(func())

def func():
    return "This is my first class", 3, 4, 5+6j, True

func()

type(func())

a = func()
print(a)
print(type(a))

print(a[0])

a, b, c, d, e = func()

print(a)
print(b)
print(c)
print(d)
print(e)

a, b, c, d = func()

print(func()[2])

def func():
    calc = 2 + 3 + 5 * 6
    return calc

func()

type(func())

def square_no(a): # a is called as argument
    return a * a

square_no(3)

def sum_(a, b):
    return a + b

sum_(3, 4)

sum_("Python", "skills")

sum_([1, 2, 3], [4, 5, 6])

sum_(b = [1, 2, 3], a = [4, 5, 6])

def sum_(a, b, c):
    return a + b + c

sum_(2, 3, 4)

sum_(2, 3)

# # default arguments

def sum__(a = 0, b = 0, c = 0):
    return a + b + c

sum__(2, 3)

def add_two_nos():
    a = int(input("Enter the first number: "))
    b = int(input("Enter the second number: "))
    return a + b

add_two_nos()

# # Write a function that take list as input and return me all numeric values

def only_numeric(a):
    n = []
    for i in a:
        if type(i) == int or type(i) == float:
            n.append(i)
    return n

only_numeric([1, 2, 3, 4, 5])

only_numeric([1, 2, 3, 4.5, "Ayush", True, [1, 2, 3, 4, 5]])

def only_numeric(a):
    n = []
    for i in a:
        if type(i) == list:
            for j in i:
                if type(j) == int or type(j) == float:
                    n.append(j)
        else:
            if type(i) == int or type(i) == float:
                n.append(i)
    return n

only_numeric([1, 2, 3, 4.5, "Ayush", True, [1, 2, 3, 4, 5]])

def sum_(a, b):
    return a + b

sum_(2, 3, 4)

# # variable length argument

def sum_(*args):
    s = 0
    for i in args:
        s = s + i
    return s

sum_(2, 3, 4, 5)

def test1(*args):
    return args

test1(1, 2.3, "Ajay", [1, 2, 3], (1, 2, 3), True)

def test1(*args, a):
    return args, a

test1(1, 2.3, "Ajay", [1, 2, 3], (1, 2, 3), True)

test1(1, 2.3, "Ajay", [1, 2, 3], (1, 2, 3), True, a = "Aman")

def return_list(*args):
    l = []
    for i in args:
        if type(i) == list:
            l.append(i)
    return l

return_list(1, 2.5, "Ayush", [1, 2, 3, 4], True, [4, 5, 6, 7])

def team(name, project):
    return f"{name} is working on {project}."

team(name="Ayush", project="Image recognition")

# # It should accept any no of arguments
# # treated as key value pair
# # kwargs = key words arguments

def kwarg_func(**kwargs):
    return kwargs

kwarg_func(a = 2, b = 3, c = [1, 2, 3], d = (4, 5, 6), e = True)

type(kwarg_func())

# # Write a function which takes variable key word arguments and return only the values which is a list

def test(**kwargs):
    for i in kwargs.keys():
        if type(kwargs[i]) == list:
            return i, kwargs[i]
        
test(a = 2, b = 3.5, c = [1, 2, 3], d = True, e = (4, 5, 6), f = [7, 8, 9])

def test1(*ayush, **aman):
    return ayush, aman

test1(1, 2, 3, a = 100, b = 200)

type(test1)

# # Python namespace

def greet():
    message = "Hello, welcome" # message is a local variable
    print(message)
    
greet()

print(message)

subpart = " to the course" # global variable >> can be accessed in and outside the function
def greet():
    message = "Hello, welcome" + subpart
    print(message)
    
greet()

print(subpart)

print(message)

# # function inside function

def marks_in_subjects(**kwargs):
    def total_marks(marks_list):
        return sum(marks_list)
    marks_list = []
    for subject, marks in kwargs.items():
        marks_list.append(marks)
    return total_marks(marks_list)

marks_in_subjects(a = 37, b = 46, c = 23)

# # calling from outside

def total_marks(marks_list):
    return sum(marks_list)
def marks_in_subjects(**kwargs):
    marks_list = []
    for subject, marks in kwargs.items():
        marks_list.append(marks)
    return total_marks(marks_list)

marks_in_subjects(a = 37, b = 46, c = 23)

def find_power(num, power):
    """This function returns the power of no

    Args:
        num (int): insert any integer value
        power (int): insert any integer value

    Returns:
        integer: power of numbers
    """
    return num ** power

find_power(2, 3)

help(find_power)

print(find_power.__doc__)
