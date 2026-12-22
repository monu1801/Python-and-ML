# # List are ordered collection of items which can store everything

print(type([]))

grocery_list  = ["Milk", "Orange", 1, 2, 3, True, (2 + 4j), 2.3]
print(grocery_list)
print(type(grocery_list))

# # List are mutable

print(grocery_list[0])
print(grocery_list[-1])
print(grocery_list[1:])
print(grocery_list[1:4])

pages = ["Title page", "chap1", "chap2", "conclusion", "index"]
print(pages[-1])
print(pages[-2])
print(pages[-3])
print(pages[-4])
print(pages[-5])

# # Append >> add element to the end of list

list1 = ["Apple", "Banana"]
list1.append("orange")
print(list1)

playlist = []
playlist.append("saare jahan se aacha")
playlist.append("Ae mere watan ke logo")
print(playlist)

print(list1)
list1[1] = "Brinjal"
print(list1)

list1.insert(1,"Banana")
print(list1)

# # extend >> used to append elements from another iterable

my_list = ["Apple", "Banana", "Orange"]
brother_list = ["Brinjal", "Potato"]

my_list.extend(brother_list)
print((my_list))

# # Concatenation

my_list = ["Apple", "Banana", "Orange"]
brother_list = ["Brinjal", "Potato"]

print(my_list + brother_list)

# # Repetation operations

print("*" * 5)

print("-" * 50)

print([0] * 10)

print([1, 2, 3] * 10)

print(list(range(1, 6)) * 3)

msg = "Your appointment is tomorrow \n"
print(msg * 3)

# # Membership in, not in

grocery_list = ["Milk", "Orange", 1, 2, 3, True, (2 + 4j), 2.3]
print(grocery_list)

print("Milk" in grocery_list)

print("Banana" in grocery_list)

print("Banana" not in grocery_list)

# # Deep copy and shadow copy

# # Shadow copy >> value will change with change in other list

a = grocery_list
print(a)

grocery_list[0] = "Banana"
print(grocery_list)

print(a)

# # Deep copy >> will not change with change in other list

b = grocery_list.copy()
print(b)

grocery_list[0] = "Guava"
print(grocery_list)

print(b)

# # Sorting lists

book_list = ["Data structure", "Algorithms", "Web Dev"]
print(sorted(book_list))

print(book_list.index("Algorithms"))

print(book_list.index("Web Dev"))

book_list = ["Data structure", "Data structure", "Algorithms", "Web Dev"]
book_list.count("Data structure")

book_list = ["Data structure", "Data structure", "Algorithms", "Web Dev"]
book_list.remove("Data structure")
print(book_list)

book_list.sort()
print(book_list)

del book_list
print(book_list)

book_list = ["Data structure", "Algorithms", "Web Dev"]
book_list.clear()
print(book_list)

book_list = ["Data structure", "Algorithms", "Web Dev"]
print(book_list.pop())

print(book_list)

book_list = ["Data structure", "Algorithms", "Web Dev"]
print(book_list.pop(1))

print(book_list)

# # List comprehension

prices = [10, 20, 30, 40, 50]
doubled_price = []
for i in prices:
    doubled_price.append(i * 2)
    
print(doubled_price)

doubled_price = [price * 2 for price in prices]
print(doubled_price)

names = ["Ajay", "binary", "sanjay"]

print([name.capitalize() for name in names])

numbers = [1, 2, 3, 4, 5]

print([num ** 2 for num in numbers])

str1 = "doc1.ppt"

print(str1.split(".")[-1])

file_name = ["doc1.ppt", "doc2.pdf", "doc3.jpg", "doc4.py"]

print([file.split(".")[-1] for file in file_name])

# # Conditional list comprehension

email_address = ["aj@gmail.com", "sj@yahoo.com", "rj@yahoo.com", "mj@gmail.com"]

print([email for email in email_address if email.endswith("@yahoo.com")])

# # Nested list comprehension

pairs = []

for x in [1, 2, 3]:
    for y in [4, 5, 6]:
        pairs.append([x, y])
        
print(pairs)

print([[x, y] for x in [1, 2, 3] for y in [4, 5, 6]])

# # List as stack and queue

# # Stack >> Last in first out principle > the last element added to the stack will be the first one to be removed.

stack_of_plates = []
stack_of_plates.append("plate1")
stack_of_plates.append("plate2")
stack_of_plates.append("plate3")
stack_of_plates.append("plate4")

print(stack_of_plates)

stack_of_plates.pop()

print(stack_of_plates)

# # Queue >> first in first > orderly sequencly manner
# # Two ends

from collections import deque

checkout = deque()

checkout.append("cus1")
checkout.append("cus2")
checkout.append("cus3")
checkout.append("cus4")

print(checkout)

while checkout:
    customer = checkout.popleft()
    print("serving", customer)

from queue import Queue

print_queue = Queue()

print_queue.put("Print job 1")
print_queue.put("Print job 2")
print_queue.put("Print job 3")

while not print_queue.empty():
    print_job = print_queue.get()
    print("printing", print_job)
