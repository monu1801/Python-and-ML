# # Polymorphism >> poly means any, morphism means forms / states
# # refers to an object taking several forms

len("Ayush")

len([1, 2, 3, 4, 5, 6])

def func(a, b):
    return a+b

func(3, 4)

func("Python", " skills")

func([1, 2, 3], [4, 5, 6])

class Teacher_lectures:
    def lec_info(self):
        print("This is lec info with teacher perspective")

class Student_lecture:
    def lec_info(self):
        print("This is lec info with student perspective")

def parcer(class_obj):
    for i in class_obj:
        i.lec_info()

obj1 = Teacher_lectures()
obj2 = Student_lecture()

class_obj = [obj1, obj2]

parcer(class_obj)

# # polymorphism >> Method overloading, Method overriding

class Student:
    def student(self):
        print("Welcome to the class")
    def student(self, name=""):
        print('Welcome to the class', name)
    def student(self, name="", course=""):
        print("Welcome to the class", name, course)

stud = Student()
stud.student()

stud.student("Ayush")

stud.student("Ayush", "Data science")

# # Method overloading >> taking different forms, the last methods overrides previous ones

class Student:
    def student(self, name="", course=""):
        print("Welcome to the class", name, course)

stud = Student()
stud.student()

stud.student("Ayush")

stud.student("Ayush", "Data science")

# # Method overriding >> method in parent class and child class with same signature, then the child class method will be executed.

class Animal:
    def sound(self):
        print("Animal sound")
class Cat(Animal):
    def sound(self):
        print("Cat mewos")

cat = Cat()
cat.sound()

# # Encapsulation >> hiding something
# # Bundling of data and methods
# # access modifier >> public, protected, private

# # public >> accessible from anywhere from outside / inside the class

class Student:
    def __init__(self, name, degree):
        self.name = name
        self.degree = degree

stud = Student("Ayush", "Master's")
stud.name

stud.degree

stud.degree = "Phd"
stud.degree

# # Private >> within the class only its accessible, use two __ to make private

class Student:
    def __init__(self, name, degree):
        self.name = name
        self.__degree = degree
    def show(self):
        # accessing the public and private data member
        print("name", self.name, "degree", self.__degree)
    

std = Student("Ayush", "Master's")
std.name

# Private attributes are accessed through class methods, not directly.

std._Student__degree

std.show()

class Car:
    def __init__(self, year, make, speed, model):
        self.__year = year
        self.__make = make
        self.__speed = speed
        self.__model = model
    def set_speed(self, speed):
        self.__speed = 0 if speed < 0 else speed
    def get_speed(self):
        return self.__speed

car = Car("1995", "Maruti", "80km", "Brezza")

car._Car__year

car._Car__model

car.get_speed()

car.set_speed(-1000)

car.get_speed()

car.set_speed(100)

car.get_speed()

class Bank:
    def __init__(self, balance):
        self.__balance = balance
    def deposit(self, amount):
        self.__balance = self.__balance + amount
    def withdraw(self, amount):
        if self.__balance >= amount:
            self.__balance = self.__balance - amount
            return True
        else:
            return False
    def get_balance(self):
        return self.__balance

acc = Bank(1000)

acc.get_balance()

acc.deposit(1000)

acc.get_balance()

acc.withdraw(2000)

acc.get_balance()

acc.withdraw(2000)

acc.get_balance()

# # Protected >> within the class its sub class protected member can be accessed, (...)

class College:
    def __init__(self):
        self._college_name = "Python"
class Student(College):
    def __init__(self, name):
        self.name = name
        College.__init__(self)
    def show(self):
        print("name", self.name, "college", self._college_name)

stud = Student("Ayush")

stud.name

stud.show()

coll = College()

coll._college_name

class College:
    def __init__(self):
        self._college_name = "Python"
class Student(College):
    def __init__(self, name):
        self.name = name
        super().__init__()
    def show(self):
        print("name", self.name, "college", self._college_name)

stud = Student("Ayush")
stud.show()
