# iterators

for i in "Pythonskills":
    print(i)

lis = [1, 2, 3, 4, 5, "Ayush"]

for i in lis:
    print(i)

for i in 5:
    print(i)

# # iterator >> is an object that is used to iterate over iterable object
# # list, tuple, dict, string, sets

s = "Pythonskills"

print(iter(s))

iter(lis)

iter(5)

for i in s:
    print(i)

a = iter(s)
print(a)

next(a)

next(a)

next(a)

while True:
    try:
        item = next(s)
        print(item)
    except StopIteration:
        break

while True:
    try:
        s = iter(s)
        item = next(s)
        print(item)
    except StopIteration:
        break

# # iterable, iterator, iterate

for i in "Pythonskills":
    print(i)

s = "Ayush" # iterable >> object which can be iterated, iterator >> to iterate the iterable is to be converted to iterator
b = iter(s)

print(next(b))
print(next(b))
print(next(b))
print(next(b))
print(next(b))
print(next(b))

a = iter([1, 2, 3, 4, 5])
print(next(a))
print(next(a))
print(next(a))
print(next(a))
print(next(a))
print(next(a))

t = iter((1, 2, 3, 4, 5))
next(t)

p = iter({1, 2, 3, 4, 5})
next(p)

a = {"sub": "ds"}
d = iter(a)
next(d)

# # generator functions
# # generator is a type of function which does not return a single value, instead return an iterator object

# regular function

def square_numbers(n):
    result = []
    for i in range(n):
        result.append(i ** 2)
    return result

square_numbers(5)

def square_numbers_generator(n):
    for i in range(n):
        yield i ** 2
        
gen = square_numbers_generator(5)

gen

next(gen)

next(gen)

next(gen)

next(gen)

next(gen)

next(gen)

range(1, 10)

for i in range(1, 10):
    print(i)

# # fibonacci series (0, 1, 1, 2, 3, 5, 8, 13, ....)

def fib(n):
    a = 0
    b = 1
    for i in range(n):
        yield a
        a, b = b, a+b
        
g = fib(1000000)

next(g)

next(g)

next(g)

next(g)

next(g)

next(g)

next(g)
