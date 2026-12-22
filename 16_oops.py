# # oops >> object oriented programming system

# # classes are blueprint or templates for creating an objects.

a = 5
print(type(a))

a = "ayush"
print(type(a))

class Car:   # naming convention >> UpperCamelCase
    pass

a = Car()  #instance, object, variable
print(type(a))

class Car:   # function / method of a car
    def accelerate(self):   # without self or anything it will give an error
        print("car is accelerating")
        
a = Car()
a.accelerate()

# # self >> a variable that represents instance of the class using which you can access attribute and method

class Car:
    def accelerate(self):
        print("car is accelerating")
    def brake(self):
        print("car is stopping")
        
a = Car()
a.brake()

class Bank:
    def deposit(self, amount):
        print("I am trying to deposit some money")
    def withdraw(self, amount_withdraw):
        print("I am trying to withdraw some money")
        
ayush = Bank()
ayush.deposit(10000)

ayush.deposit(10000)

class Bank:
    amount = 1000
    def deposit(self, amount):
        print("I am trying to deposit some money")
    def withdraw(self, amount_withdraw):
        print("I am trying to withdraw some money")
        
print(Bank.amount)

ayush = Bank()
ayush.amount

ayush

class Listops:
    
    l = [1, 2, 3, 4, 5, 6]
    
    def extract_even(self, l):
        l1= []
        for i in l:
            if i % 2 == 0:
                l1.append(i)
        return l1
    
    def extract_odd(self, l):
        l1= []
        for i in l:
            if i % 2 != 0:
                l1.append(i)
        return l1
    
ops1 = Listops()
ops1.l

ops1.extract_even(ops1.l)

ops2 = Listops()
ops2.extract_odd(ops2.l)

class Listops:
    
    def __init__(self, l):
        self.l = l
        
    def extract_even(self, l):
        l1= []
        for i in l:
            if i % 2 == 0:
                l1.append(i)
        return l1
    
    def extract_odd(self, l):
        l1= []
        for i in l:
            if i % 2 != 0:
                l1.append(i)
        return l1
    
obj1 = Listops([1, 2, 3, 4, 5])
obj1.extract_even(obj1.l)

obj1 = Listops([1, 2, 3, 4, 5])
obj1.extract_even([1, 2, 3, 4, 5])

class Listops:
    
    def __init__(self, l):
        self.l = l
        
    def extract_even(self):
        l = self.l
        l1= []
        for i in l:
            if i % 2 == 0:
                l1.append(i)
        return l1
    
    def extract_odd(self):
        l = self.l
        l1= []
        for i in l:
            if i % 2 != 0:
                l1.append(i)
        return l1
    
obj1 = Listops([1, 2, 3, 4, 5])
obj1.extract_odd()

obj1.l

obj2 = Listops([1, 4, 5, 8, 9, 12])
obj2.extract_even()

class Listops:
    
    def __init__(self, l):
        self.l1 = l
        
    def extract_even(self):
        l = self.l1
        l1= []
        for i in l:
            if i % 2 == 0:
                l1.append(i)
        return l1
    
    def extract_odd(self):
        l = self.l1
        l1= []
        for i in l:
            if i % 2 != 0:
                l1.append(i)
        return l1
    
obj1 = Listops([1, 2, 3, 4, 5])
obj1.l1

obj1.l1

class Book:
    
    def __init__(self, name, author, title):
        self.name_of_book = name
        self.book_author = author
        self.title_name = title
        
    def extract_details_name_title(self):
        print(self.name_of_book, self.title_name)
        
    def extract_details_name_author(self):
        print(self.name_of_book, self.book_author)
        

student1 = Book("ML", "Murphy", "Linear Regression")
student1.extract_details_name_title()

student2 = Book("DL", "abc", "CNN")
student2.extract_details_name_author()

student2.name_of_book

class Book:
    
    def __init__(self):
        self.name_of_book = "DSA"
        self.book_author = "Cormen"
        self.title_name = "Stacks"
        
    def extract_details_name_title(self):
        print(self.name_of_book, self.title_name)
        
    def extract_details_name_author(self):
        print(self.name_of_book, self.book_author)
        
student1 = Book()
student1.extract_details_name_author()

student2 = Book()
student2.extract_details_name_author()
