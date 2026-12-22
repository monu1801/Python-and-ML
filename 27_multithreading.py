# # A process is an instance of a computer program
# # executable progeam, data, execution context
# # 4 processor parallely >> multiprocessing
# # multiple theads in processor / core >> multi threading

import time

start = time.perf_counter()

def test_func():
    print("do something")
    print("sleep for 1 sec")
    time.sleep(1)
    print("done with sleeping")
    
test_func()

end = time.perf_counter()

print(f"The program finished in {round(end - start, 2)} seconds.")

import time

start = time.perf_counter()

def test_func():
    print("do something")
    print("sleep for 1 sec")
    time.sleep(1)
    print("done with sleeping")
    
test_func()
test_func()

end = time.perf_counter()

print(f"The program finished in {round(end - start, 2)} seconds.")

import time
import threading

start = time.perf_counter()

def test_func():
    print("do something")
    print("sleep for 5 sec")
    time.sleep(5)
    print("done with sleeping")
    
t1 = threading.Thread(target=test_func)
t2 = threading.Thread(target=test_func)

t1.start() # to start the threading
t2.start()

t1.join() # in order to first execute the threads and then the execution of main program
t2.join()

end = time.perf_counter()

print(f"The program finished in {round(end - start, 2)} seconds.")

import time
import threading

start = time.perf_counter()

def test_func():
    print("do something")
    print("sleep for 1 sec")
    time.sleep(1)
    print("done with sleeping")
    
threads = []
    
for i in range(10):
    t = threading.Thread(target=test_func)
    t.start()
    threads.append(t)
    
for thread in threads:
    thread.join()

end = time.perf_counter()

print(f"The program finished in {round(end - start, 2)} seconds.")

import time
import threading

start = time.perf_counter()

def test_func(args):
    print("do something")
    print(f"sleep for {args} sec")
    time.sleep(args)
    print("done with sleeping")
    
threads = []
    
for i in range(10):
    t = threading.Thread(target=test_func, args=[2])
    t.start()
    threads.append(t)
    
for thread in threads:
    thread.join()

end = time.perf_counter()

print(f"The program finished in {round(end - start, 2)} seconds.")

# # Input / output bound task >> performance can be improved using multithreading >> reading writing files, network communication, database query

url_list = [
    'https://github.com/itsfoss/text-files/blob/master/agatha_complete.txt',
    'https://github.com/itsfoss/text-files/blob/master/agatha.txt',
    'https://github.com/itsfoss/text-files/blob/master/sample_log_file.txt',
    'https://github.com/itsfoss/text-files/blob/master/sherlock.txt'
]

import time
import threading
import urllib.request

start = time.perf_counter()

url_list = [
    'https://github.com/itsfoss/text-files/blob/master/agatha_complete.txt',
    'https://github.com/itsfoss/text-files/blob/master/agatha.txt',
    'https://github.com/itsfoss/text-files/blob/master/sample_log_file.txt',
    'https://github.com/itsfoss/text-files/blob/master/sherlock.txt'
]

data_list = ["data1.txt", "data2.txt", "data3.txt", "data4.txt"]

def file_download(url, filename):
    urllib.request.urlretrieve(url, filename)
    
threads = []
    
for i in range(len(url_list)):
    t = threading.Thread(target=file_download, args=(url_list[i], data_list[i]))
    t.start()
    threads.append(t)
    
for thread in threads:
    thread.join()

end = time.perf_counter()

print(f"The program finished in {round(end - start, 2)} seconds.")

import time
import concurrent.futures
import urllib.request

start = time.perf_counter()

url_list = [
    'https://github.com/itsfoss/text-files/blob/master/agatha_complete.txt',
    'https://github.com/itsfoss/text-files/blob/master/agatha.txt',
    'https://github.com/itsfoss/text-files/blob/master/sample_log_file.txt',
    'https://github.com/itsfoss/text-files/blob/master/sherlock.txt'
]

data_list = ["data11.txt", "data22.txt", "data33.txt", "data44.txt"]

def file_download(url, filename):
    urllib.request.urlretrieve(url, filename)
    
with concurrent.futures.ThreadPoolExecutor() as executor:
    executor.map(file_download, url_list, data_list)

end = time.perf_counter()

print(f"The program finished in {round(end - start, 2)} seconds.")

# # Shared variable across all the thread

start = time.perf_counter()

shared_counter = 0
counter_lock = threading.Lock()

def increment_shared_counter(x):
    global shared_counter
    with counter_lock:
        shared_counter = shared_counter + 1
        print(f"Thread {x}: incremented shared counter to {shared_counter}")
        time.sleep(1)
        
threads = [threading.Thread(target=increment_shared_counter, args=(i,)) for i in [1, 2, 3, 4, 5, 6]]

for thread in threads:
    thread.start()
    
for thread in threads:
    thread.join()
    
end = time.perf_counter()

print(f"The program finished in {round(end - start, 2)} seconds.")

start = time.perf_counter()

shared_counter = 0
counter_lock = threading.Lock()

def increment_shared_counter(x):
    global shared_counter
    with counter_lock:
        shared_counter = shared_counter + 1
        print(f"Thread {x}: incremented shared counter to {shared_counter}")
        time.sleep(1)
        
        
with concurrent.futures.ThreadPoolExecutor() as executor:
    thread_args = [1, 2, 3, 4, 5, 6]
    executor.map(increment_shared_counter, thread_args)
        
end = time.perf_counter()

print(f"The program finished in {round(end - start, 2)} seconds.")
