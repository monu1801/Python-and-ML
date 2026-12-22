# # Set >> sets are collection of unique and unordered elements.
# # don't allow duplicate elements >> not maintain any order and it will not be indexed.

s = {}
print(type(s))

s = {1, 2, 3, 4}
print(type(s))

s = {1, 2, 1, 1, 2, 2, 1, 2, 'ayush', 'Ayush', 'ayush'}
print(s)

list1 = [2, 3, 4, 4, 4, 5, 5]
s = set(list1)
print(s)

print(list(s))

print(s[0])

a = {1, 2, 3, 4, 4, 3, 2, [1, 2, 3]}
print(a)

s = {1, 2, 3, 3, 2, 1, 1, 2, (1, 2, 3)}
print(s[0])

print(s[::-1])

for i in s:
    print(i)

print(len(s))

s = {1, 2, 3, 1, 2, (1, 2, 3)}
s.add(100)
print(s)

s.pop()
print(s)

s.remove(2)
print(s)

s.update(2) # update will not work with integer
print(s)

s.update("2")
print(s)

del s
print(s)

s = {(1, 2, 3), 100, '2', 3}
s.clear()
print(s)

s = {(1, 2, 3), 100, '2', 3}
s.discard('2')
print(s)

s.remove(5) # remove will throw an error if the given element is not present in set

s.discard(5) # error will not be thrown if element is not present
print(s)

# # Set operations

# # Union :- combines elements from two sets excluding duplicates
# # Intersection :- only common elements between sets
# # Difference :- return the elements that is present in first set and not in second
# # Symmetric difference :- returns elements that are present in either of sets but not in both

s1 = {"hiking", "reading", "coding"}
s2 = {"coding", 'photography', "travelling"}

# # intersecting >> &

s1 = {"hiking", "reading", "coding"}
s2 = {"coding", 'photography', "travelling"}

print(s1 & s2)

# # Union >> | 

print(s1 | s2)

# # Difference >> -

print(s1 - s2)

# # Symmetric difference >> ^

print(s1 ^ s2)

# # Frozen set >> immutable versions of set, cannot be changed, added or removed

my_frozenset = frozenset([1, 2, 3, 4, 4, 5, 5])
type(my_frozenset)

my_frozenset.add(5, 6, 7)

my_frozenset.pop()

for i in my_frozenset:
    print(i)
