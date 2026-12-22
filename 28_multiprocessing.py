import multiprocessing
import time

start = time.perf_counter()

def test_func():
    print("do something")
    print("sleep for 1 sec")
    time.sleep(1)
    print("done with sleeping")
    
p1 = multiprocessing.Process(target=test_func)
p2 = multiprocessing.Process(target=test_func)

p1.start()
p2.start()

p1.join()
p2.join()

end = time.perf_counter()

print(f"The program finished in {round(end - start, 2)} seconds.")

import multiprocessing
import time

start = time.perf_counter()

def test_func():
    print("do something")
    print("sleep for 1 sec")
    time.sleep(1)
    print("done with sleeping")
    
processes = []

for i in range(10):
    p = multiprocessing.Process(target=test_func)
    p.start()
    processes.append(p)
    
for process in processes:
    process.join()

end = time.perf_counter()

print(f"The program finished in {round(end - start, 2)} seconds.")

import multiprocessing
import time

start = time.perf_counter()

def square(index, value):
    value[index] = value[index] ** 2
    
arr = multiprocessing.Array('i', [1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    
processes = []

for i in range(10):
    p = multiprocessing.Process(target=square, args=(i, arr))
    p.start()
    processes.append(p)
    
for process in processes:
    process.join()
    
print(list(arr))

end = time.perf_counter()

print(f"The program finished in {round(end - start, 2)} seconds.")

import multiprocessing
import time

start = time.perf_counter()

def square(no):
    result = no * no    
    print(f"The square of {no} is {result}. ")

numbers = [2, 3, 4, 5, 6, 7]

with multiprocessing.Pool() as pool:
    pool.map(square, numbers)
    
end = time.perf_counter()

print(f"The program finished in {round(end - start, 2)} seconds.")

import multiprocessing

def enroll_students(student_queue):
    for student in ["Ayush", "Aman", "Ankit", "Aryan", "Abhi"]:
        student_queue.put(f"enroll {student}")

def register_students(student_queue):
    while True:
        enrollment_req = student_queue.get()
        if enrollment_req is None:
            break
        print(f"Registar: {enrollment_req}")
        
if True:
    student_queue = multiprocessing.Queue()
    enrollment_process = multiprocessing.Process(target=enroll_students, args=(student_queue, ))
    registration_process = multiprocessing.Process(target=register_students, args=(student_queue, ))
    
    enrollment_process.start()
    registration_process.start()
    
    enrollment_process.join()
    registration_process.join()

import concurrent.futures
import time

start = time.perf_counter()

def test_func(i):
    print("do something")
    print("sleep for 1 sec")
    time.sleep(1)
    print("done with sleeping")
    
with concurrent.futures.ProcessPoolExecutor() as executor:
    executor.map(test_func, range(10))
    
end = time.perf_counter()

print(f"The program finished in {round(end - start, 2)} seconds.")
