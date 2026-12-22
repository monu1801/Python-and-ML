# # r >> read mode
# # w >> write mode
# # a >> appending mode
# # r+ >> both reading and writing

file = open("file.txt", "w")

file.write("Hello, this is my first line") # number below is number of bytes

file.close()

# # File attribute

file

file.closed

file = open("file.txt", "w")

file.closed

file.close()

file.name

file.mode

file.write("This is my second line")

file = open("file.txt", "w")

file.write("This is second line")
file.close()

file = open("file.txt", "w")
file.write("This is my first line \n")
file.write("This is my second line \n")
file.write("This is my third line \n")
file.write("This is my fourth line \n")
file.write("This is my fifth line \n")
file.close()

file = open("file.txt", "a")
file.write("This is my sixth line")
file.close()

file = open("file.txt", "r")

file.write("Hello")

for i in file:
    print(i)

file.read()

print(file.read()) # here the cursor or pointer is at last position

file.tell() # it tells the current position of the cursor

file.seek(0)

file.read()

f = open("file.txt", "r")
print(f.readline())
f.close()

file = open("file.txt", "r")
file.seek(0)
print(file.read())
file.close()

f = open("file.txt", "r")
print(f.readlines())
f.close()

import os

import Pythond


Pythond

os.getcwd()

ls # type: ignore

os.path.getsize("file.txt")

os.mkdir("test")

os.mkdir("test/test1")

os.mkdir("test2/test3")

os.makedirs("1/2/3/4")

os.listdir()

os.mkdir("feat")

os.rmdir("feat")

os.rmdir("test")

import shutil

shutil.rmtree("1")

os.getcwd()

f = open("/home/ayush/CODE/Python-and-ML/test/test1/file_test.txt", "w")

shutil.copy("/home/ayush/CODE/Python-and-ML/test/test1/file_test.txt", "/home/ayush/CODE/Python-and-ML")

os.mkdir("test_move")

shutil.move("/home/ayush/CODE/Python-and-ML/test/test1/file_test.txt", "/home/ayush/CODE/Python-and-ML/test_move")

os.remove("file_test.txt")

with open("file.txt", "r") as f:
    line = f.readline()
    print(line)
