# # Dictionary is a data structure that stores data as key value pair
# # Unordered, keys are unique and immutable

d = {}
print(type(d))

d = {"name": "Ayush", "email": "ayush@gmail.com", "contact": 12345}
print(d)

print(d["name"])
print(d["email"])

d["name"] = "Aman"
print(d)

d = {"name": "Ayush", "email": "ayush@gmail.com", "contact": 12345, "name": "Ajay"}
print(d)

d = {1: "abc"}
print(d)

d = {101: "abc"}
print(d)

d = {1.2: "abc"}
print(d)

d = {True: "abc"}
print(d)

# [SyntaxError example] d = {#: "abc"}

# [SyntaxError example] d = {@: "abc"}

d = {[1, 2, 3]: "abc"}

d = {(1, 2, 3): "abc"}
print(d)

d = {{1, 2, 3}: "abc"}

d = {{"key": 123}: "abc"}

d = {"name": "Ayush", "email": "ayush@gmail.com", "contact": 12345, "name": "Ajay"}
print(d)

d = {"name": ["Ajay", "Bijay", "Sanjay"], "course": ("ds", "ml")}
d.clear()
print(d)

d = {"name": ["Ajay", "Bijay", "Sanjay"], "course": ("ds", "ml")}
print(len(d))

print(d.keys())

print(d.values())

print(d.items())

d1 = d.copy()
print(d1)

del d1
print(d1)

print(d.pop())

print(d.pop("course"))

print(d)

d1 = {"course": "DS", "start": "20th mar"}
print(d1)

d.update(d1)
print(d)

print(d.get("start"))

d.fromkeys((1, 2, 3), ("a", "b", "c"))

# # Dictionary comprehension

students = ["Arun", "Ajay", "Bob"]
marks = [80, 95, 90]

student_marks = {}

for student, mark in zip(students, marks):
    student_marks[student] = mark
    
print(student_marks)

for i in zip(students, marks):
    print(i)

{student: marks for student, marks in zip(students, marks)}

user_id = [1, 2, 3]
user_name = ["a21", "a22", "a33"]
{u_id:u_name for u_id, u_name in zip (user_id, user_name)}

employee_records = {
    'E001': {'name': 'John Doe', 'department': 'Engineering', 'salary': 75000},
    'E002': {'name': 'Jane Smith', 'department': 'Marketing', 'salary': 65000},
    'E003': {'name': 'David Lee', 'department': 'Finance', 'salary': 80000},
}

employee_records['E001']

# # Dictionary view objects

employee_records.keys()

employee_records.values()

employee_records = {
    'E001': {'name': 'John Doe', 'department': 'Engineering', 'salary': 75000},
    'E002': {'name': 'Jane Smith', 'department': 'Marketing', 'salary': 65000},
    'E003': {'name': 'David Lee', 'department': 'Finance', 'salary': 80000},
}
employee_records.items()
