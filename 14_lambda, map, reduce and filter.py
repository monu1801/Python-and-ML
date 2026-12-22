# # lambda >> anonymous function
# # syntax: lambda arguments: expression

def square(x):
    return x ** 2

square(2)

sq_lambda = lambda x: x ** 2
sq_lambda(5)

add = lambda a, b: a + b
add(3, 4)

is_even = lambda x: x % 2 == 0
is_even(4)

x = ["Python", "Data Science", "Ajay"]
sorted_words = sorted(x , key = lambda x: len(x))
print(sorted_words)

fib = lambda n: n if n <= 1 else fib(n-1) + fib(n-2)
[fib(i) for i in range(10)]

# # factorial of 5 = 5 * 4 * 3 * 2 * 1

def fact_num(n):
    if n == 0:
        return 1
    else:
        return n * fact_num(n-1)

fact_num(5)

lambda n: 1 if n == 0 else n * fact_num(n-1)

fact_num(5)

# # map >> executes a specified function for each of item of an iterable

l = [1, 2, 3, 4, 5]

def square(l):
    sq = []
    for i in l:
        sq.append(i ** 2)
    return sq

square(l)

def squ(x):
    return x ** 2

map(squ, l)

list(map(squ, l))

def add(x):
    return x + 10

list(map(add, l))

# # using lambda

list(map(lambda x: x ** 2, l))

list(map(lambda x: x + 10, l))

a = lambda x: x ** 2
list(map(a, l))

l = ["1", "2", "3", "4", "5"]
list(map(lambda x: int(x), l))

l1 = [100, 200, 300, 400]
l2 = [1, 2, 3, 4]

list(map(lambda x, y: x + y, l1, l2))

a = "Python Skills"
list(map(lambda x: x.upper(), a))

words = ["ayush", "python"]
list(map(str.capitalize, words))

grades = ["A", "B", "C", "D"]
list(map(lambda grade: 4 if grade == "A" else (3 if grade == "B" else 2), grades))

# # reduce >> folding or reduction

from functools import reduce

l = [1, 2, 3, 4, 5, 6]
reduce(lambda x, y: x + y, l)

def add (x, y):
    return x + y

reduce(add, l)

l = [1, 2, 3, 4, 5, 6]
reduce(lambda x, y, z: x + y + z, l)

reduce(lambda x, y: x + y, [])

reduce(lambda x, y: x + y, [1])

reduce(lambda x, y: x * y, [1])

reduce(lambda x, y: x * y, l)

words = ["Data", "Science", "Courses"]
reduce(lambda x, y: x + " " + y, words)

numbers = [1, 2, 5, 100, 6, 9, 5000]
reduce(lambda x, y: x if x > y else y, numbers)

def factorial(n):
    return reduce(lambda x, y: x * y, range(1, n+1))

factorial(5)

# # filter function >> is used to filter elements from an iterable based on some certain conditions
# # syntax >> filter(function, iterable)

l

filter(lambda x: x % 2 ==0, l)

list(filter(lambda x: x % 2 ==0, l))

list(filter(lambda x: x % 2 !=0, l))

l1 = [-2, -1, 4, 5, 6]
list(filter(lambda x: x < 0, l1))

list(filter(lambda x: x >= 0, l1))

s = ["Ayush", 'CMU', "Data", "Python skills"]
list(filter(lambda x: len(x) > 3, s))

def check_even(num):
    if num % 2 == 0:
        return True
    return False

num = [1, 2, 3, 4, 5, 8, 10]
list(filter(check_even, num))
