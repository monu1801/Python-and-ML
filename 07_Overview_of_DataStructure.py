# # Data structure > way of organizing and storing data so that it can be accessed and manipulated efficiently.

# # List > It is an ordered collection of elements that can be of any datatypes, integer, float
# # List are mutable (change the element after creation)

num = [1, 2, 3, 4, 5]
print(type(num))

print(num[2])

lis = [1, 2, "ayush", True, 3 + 7j]
print(type(lis))

lis.append("Python Skills")
print(lis)

lis.remove("ayush")
print(lis)

lis = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(type(lis))

print(lis[0][1]) # 2

shopping_list = ["Banana", "Apple", 3, 4.5, True]
type(shopping_list)

for items in shopping_list:
    print(items, end=" ")

# # Tuples > immutable

point = (2, 4)
print(type(point))

point  = ("Ayush", 1, 2, 3.4)
print(type(point))

name = ("Ayush", "Ankit", "Aman")
print(name[1])

name[1] = "Banglore" #Error

bag1 = ("a", "b")
bag2 = ("c", "d")

chocolate_bag = (bag1, bag2)
print(chocolate_bag)

for bag in chocolate_bag:
    for choc in bag:
        print(choc)

# # Sets > are unordered collections of unique elements

s = {"red", "blue"}
print(type(s))

s = {1, 1, 1, "a", 'a'}
print(s)
print (s[0])

s = {"a", 1.3}
s.add("Python Skills")
print(s)

s.add("Python Skills") # It always add unique element
print(s)

s.remove("Python Skills")
print(s)

grocery_list = {"apple", "banana", "orange", "banana", "orange"}
print(grocery_list)

# # Dictionaries > data is stored in key value pair

s = {}
print(type(s))

my_dict = {"key_course" : "data science", "duration" : 2}
print(my_dict)
print(type(my_dict))

phonebook = {"Dad" : 1234, "Mom" : 234}
print(phonebook["Dad"])

phonebook = {"Dad" : 1234, "Mom" : 234, "Dad" : 789}
print(phonebook)

print(phonebook.keys())
print(phonebook.values())

phonebook["Dad"] = "I have changed any no"
print(phonebook)

from array import  array # array is similar to list > stores homogeneous data

a = array('i', [1, 2, 3, 4])
print(a)
print(a[0])

a = array('i', [1, 2, 3, 4, "ayush"])
print(a) # Error
