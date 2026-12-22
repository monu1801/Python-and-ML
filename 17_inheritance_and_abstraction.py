# # Inheritance >> refers to process of child class receiving the properties of parent class

# # class BaseClass:
# #    body of base class
# # class DerivedClass(BaseClass):
# #    body of derived class

# # single inheritance >> when a class has only one parent class

class Father:
    def father_property(self):
        print("This is father property")
class Son(Father):
    def job(self):
        print("son has a job")
        
child_obj = Son()
child_obj.job()

child_obj.father_property()

father_obj = Father()
father_obj.father_property()

# A parent instance cannot call a method defined only on its child class.

# # parent class will not have access to the property of child class but child class will have access to both

class Fruit:
    def fruit_info(self):
        print("Inside parent class")
class Apple(Fruit):
    def apple_info(self):
        print("Inside the child class")
        
obj = Apple()
obj.apple_info()

obj.fruit_info()

class Fruit:
    def fruit_info(self):
        print("Inside parent class")
class Apple(Fruit):
    def fruit_info(self):
        print("Inside Child class")
    def apple_info(self):
        print("Inside the child class")
        
apple = Apple()
apple.apple_info()

apple.fruit_info() # Method overriding , child class is very powerful

# # Multi-level inheritance

class GrandFather:
    def prop_grandfather(self):
        print("I am your grandfather")
class Father(GrandFather):
    def prop_father(self):
        print("I am your father and having property of mine and your grandfather")
class Son(Father):
    def prop_son(self):
        print("I am son and having property of my both father and grandfather")

son = Son()
son.prop_father()

son.prop_grandfather()

class Vehicle:
    def vehicle_info(self):
        print("Inside vehicle class")
class Car(Vehicle):
    def car_info(self):
        print("Inside a car class")
class SportsCar(Car):
    def sports_car_info(self):
        print("Inside sports car class")
        
sports_car = SportsCar()
sports_car.sports_car_info()

sports_car.car_info()

sports_car.vehicle_info()

class Vehicle:
    def vehicle_info(self):
        print("Inside vehicle class")
class Car(Vehicle):
    def car_info(self):
        print("Inside a car class")
class SportsCar(Car):
    def vehicle_info(self):
        print("Inside sports car class")
        
car = SportsCar()
car.vehicle_info() # method overirding

# # Multiple inheritance >> one child class may inherit from multiple parent class

class ParentClass1:
    def method1(self):
        print("method 1 of Parent class 1")
class ParentClass2:
    def method2(self):
        print("method 2 of Parent class 2")
class ChildClass(ParentClass1, ParentClass2):
    def child_method(self):
        print("Child method")
        
child = ChildClass()
child.method1()

child.method2()

class A:
    def method(self):
        print("Method of class A")
class B(A):
    def method(self):
        print("Methods of class B")
class C(A):
    def method(self):
        print("Method of class c")
class D(B, C): # first one will be called
    pass

d = D() # diamond problem
d.method()

# # hirarchical inheritence

class Vehicle:
    def info(self):
        print("This is vehicle")
class Car(Vehicle):
    def car_info(self, name):
        print("This is car info", name)
class Truck(Vehicle):
    def truck_info(self, name):
        print("This is a truck info", name)
        
car = Car()
car.info()

car.car_info("BMW")

truck = Truck()
truck.info()

truck.truck_info("Ford")

# # Hybrid inheritence >> multiple types or combinaion of different inheritence

class Vehicle:
    def vehicle_info(self):
        print("Inside vehicle class")
class Car(Vehicle):
    def car_info(self):
        print("Inside car class")
class Truck(Vehicle):
    def truck_info(self):
        print("Inside truck class")
class SportsCar(Car):
    def sports_car_info(self):
        print("Inside sports car info")
        
s_car = SportsCar()
s_car.car_info()

s_car.sports_car_info()

s_car.vehicle_info()

# # Abstraction >> concept of hiding the complex implementation

from abc import ABC, abstractmethod

class PythonSkills(ABC):
    
    @abstractmethod
    def students_details(self):
        pass
    
    @abstractmethod
    def student_assignment(self):
        pass
    
    @abstractmethod
    def student_marks(self):
        pass

class DataScience(PythonSkills):
    def students_details(self):
        return "Data science course student details"
    def student_assignment(self):
        return "Data science course student assignment"
    def student_marks(self):
        return "give data science course student marks"

class WebDev(PythonSkills):
    def students_details(self):
        return "Web development course student details"
    def student_assignment(self):
        return "This will return student assignment of web dev class"
    def student_marks(self):
        return "Give web dev student marks"

ds = DataScience()
ds.students_details()

wb = WebDev()
wb.student_marks()

class Shape(ABC):
    
    @abstractmethod
    def calculate_area(self):
        pass
    
class Rectangle(Shape):
    def calculate_area(self):
        return "Area of rectangle is length x breadth"

class Circle(Shape):
    def calculate_area(self):
        return "Area of circle is pi * r^2"

rect = Rectangle()
rect.calculate_area()

circle = Circle()
circle.calculate_area()
