# # String is a sequence of character
# # Characters represented using numerical values
# # ASCII (7 bits) and UNICODE (16 bits)
# # UTF-8, UTF 16 >> popular encoding schemes

# # ASCII Representation

char = "A"
print(ord(char))

print(ord("B"))

print(ord("a"))

print(chr(101))

# # UNICODE Representation

print('\u03A9')

print('\u03A3')

print('\u0973')

print(chr(540))

string1 = 'PythonSkills'
print(type(string1))

# [SyntaxError example] print('Python Skills)

# [SyntaxError example] print('I'am a good student')

print("I'm a good student")

print('''I"am a good student''')

'''I'm a good student.
I study at Python Skills
I am data scientist'''

# # Concatenation of string >> Combining of two string

string1 = "hello"
string2 = "world"

print(string1 + ", " + string2)

print("String" + " > " + "concatenation")

# # Extract a string

string1 = "I am a good student"
print(string1[0:5])
print(string1[4:12])

string2 = 'hello world'
print(string2[0:])
print(string2[0:7:2])
print(string2[::-1])

s = "PythonSkills"
print(s[9])

# # Stirng are immutable

s[1] = "x"
print(s)

print(len(s))

s = "I am a student"
print(len(s))

# # Modification of string

s = "I am a student"
s.replace("student", "teacher")

address = "123 suhana apt, marathali, Banglore"
address.replace("apt", "Apartment")

text = "BRB, TTYL, LOL"
text.replace("BRB", "Be right back").replace("TTYL", "Talk to you later").replace("LOL", "Laughing out loud")

text = "Hello, world"
print(text.lower())
print(text.upper())
print(text.title())

text1 = "I am Is A Student"
print(text1.swapcase())
print(text1.capitalize())

# # String searching

sentence = "I am a student at Python Skills"
"am" in sentence

sentence = "I am a student at Python Skills"
search_word  = "am"

if search_word in sentence:
    print("The search word is present")
else:
    print("Not")

email = "ayush@gmail.com"

if "@" in email:
    print("Valid email")
else:
    print("Invalid")

document = "some_file.pdf"

if ".pdf" in document:
    print("It's a pdf file")
else:
    print("Not")

# # String comparison

str1 = "Hello"
str2 = "hello"

print(str1 == str2)

str1 = "Hello"
str2 = "Hello"

print(str1 == str2)

reg_username = ["Python", "Python", "Python"]
new_user = "Python"

if new_user in reg_username:
    print("Already in use")
else:
    print("Username is available")

product_code = "P123"
scanned_code = input("Scan the product code")

if product_code == scanned_code:
    print("The price is 100")
else:
    print("Talk to reception")

# # String ordering

names = ["Ajay", "Nakula", "Bee"]
print(sorted(names))

# # Common string operations

input_str = "    PythonSKILLS    "
print(input_str.strip())

input_str = "    Python SKILLS    "
print(input_str.strip())

# # String splitting

data = "Ajay, data science, teacher"

teacher_info = data.split(',')
print(teacher_info)

name = teacher_info[0]
teacher = teacher_info[1]
designation = teacher_info[2]

print(name)
print(teacher)
print(teacher.strip())
print(designation)
print(designation.strip())

# # Escape sequence :- special combination of characters used within a string

address = """123, sanmukha villa,
marathali,
banglore"""

address

address = """123, sanmukha villa,
marathali,
banglore"""

print(address)

# # "\n" >> to insert a new line character

address = """123, sanmukha villa, \nmarathali, \nbanglore"""
print(address)

# # "\t" :- escape character

table = "Name\tAge\tGrade\nAlice\t20\tA\nRam\t30\tA+"
print(table)

# # "\" :- single quote escape

file_path = "C:\\USERS\\DOWNLOAD\\FILES.txt"
print(file_path)

# [SyntaxError example] file_path = "C:\USERS\DOWNLOAD\FILES.txt"
# [SyntaxError example] print(file_path)

# [SyntaxError example] str1 = 'I can't believe its a friday'
# [SyntaxError example] print(str1)

str1 = 'I can\'t believe it\'s a friday'
print(str1)

# # Carriage return "\r" >> moves the cursor to the beginning of line

print("Hello, I am \rAjay. I am going to Delhi")

# # String formatting :- 
# # creating string with placeholder for variables

username = "Shyam"
greeting = f"Hello {username}, how are you?"
print(greeting)

# # Older style

name = "Python Skills"
greeting = "Hello %s! wish you a wonderful day" %name
print(greeting)

# # .format

template = "Hello, {} welcome to {}."
message = template.format("Ayush", 'Python Skills')
print(message)

# # f string :- formatted string literals

course = "Python data + frontend"
duration = 4
print(f"My course is {course} and it\'s duration is {duration} years.")

user_name = "Ayush"
post_date = '2024-02-22'

print(f"Hello user {user_name}, Today is {post_date}")

# # Convert celsius to farenheit

celsius = 30
print(f"{celsius} is equal to {(celsius * 9/5) + 32}F")

str1 = "Python Skills"
print(str1.startswith("P"))

str1 = "Python Skills"
print(str1.startswith("p"))

str1 = "Python Skills"
print(str1.endswith("s"))

str1 = "Python Skills"
print(str1.endswith("a"))

a = "acd123"
print(a.isalnum())

a = "acd"
print(a.isalnum())

s = "Pythonskills"
print(len(s))

count = 0
for i in s:
    print(i)
    count = count + 1
print(count)

print(list(range(len(s))))

for ch in range(len(s)):
    print(ch)
    print(s[ch])
