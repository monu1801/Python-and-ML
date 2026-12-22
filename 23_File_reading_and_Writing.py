text_content = """
example 1
example 2
example 3
"""

with open("example.txt", "w") as file:
    file.write(text_content)

with open("example.txt", "r") as file:
    data = file.read()
    print(data)

# # CSV >> comma separated values

data = [["Name", "Course", "Fee"],
["Ayush", "DS", "1000"],
["Bijay", "ML", "2000"]]

data

for i in data:
    print(i)

import csv

with open("example_csv.csv", "w") as f:
    w = csv.writer(f)
    for i in data:
        w.writerow(i)

with open("example_csv.csv", "r") as f:
    r = csv.reader(f)
    for i in r:
        print(i)

# # JSON >> javascript object notation

data = {"name": "Ayush",
        "course": "DA",
        "fee": 2000}

type(data)

import json

with open("json1.json", "w") as f:
    json.dump(data, f)

with open('json1.json', "r") as f:
    data = json.load(f)
    print(data)

with open("test_bin.bin", "wb") as f:
    f.write(b"\x48\x65\x6c\x6c\x6f\x2c\x20\x57\x6f\x72\x6c\x64\x21")

with open("test_bin.bin", "rb") as f:
    print(f.read())

# # Buffer reading >> allows programmes to read the data in chunks.
# # Buffer writing

import io

with open("test_buf.txt", "wb") as f:
    file = io.BufferedWriter(f)
    file.write(b"Hello")
    file.write(b"Ayush")
    file.write(b"Aman")
    file.flush()

with open("test_buf.txt", "rb") as f:
    file = io.BufferedReader(f)
    data = file.read(2)
    print(data)
