t = ()
print(type(t))

# # Tuples are ordered collection of elements, heterogeneous
# # Tuples are immutable

tuple1 = ("Pythonskills", 7 + 3j, True, 1, 2, 3, 4, 5.45)
print(type(tuple1))

print(tuple1[0])

# # Tuples are immutable

tuple1[0] = "data"

emp_id = (1, 2, 3, 4, 5)
emp_id[0] = 100

tuple1 = ('Pythonskills', 7 + 3j, True, 1, 2, 1, 1, 2, 2.2)
print(tuple1.count(1))
print(tuple1.count(2))

tuple1 = ('Pythonskills', 7 + 3j, True, 1, 2, 1, 1, 2, 2.2)
print(tuple1.index(2))
print(tuple1.index('Pythonskills'))

tuple1 = ('Pythonskills', 7 + 3j, True, 1, 2, 1, 1, 2, 2.2)
print(tuple1 * 2)

print(tuple1[::-1])

for i in tuple1:
    print(i, type(i))

t1 = (1, 2, 100, 4, 5)
print(max(t1))
print(min(t1))

t2 = (2, 3, 500)
print((t1, t2))

t3 = (t1, t2)
print(t3)

del t3
print(t3)

print(len(t1))

print(100 in t1)

print('Pythonskills' in tuple1)

print('Pythonskills' not in tuple1)

print(t1)
print(t2)
print(t1 + t2)
