"""creating class"""
class Student:
    college_name="ABC College" #class attribute
    def __init__(self, name, marks): #constructor
        self.name = name #object or instance attribute
        self.marks =marks
        print("adding new student in dataase..")

    def welcome(self):
        print("welcome student ", self.name)

    def get_marks(self):
        return self.marks

""" creating object(instance) """
s1 = Student("Karan", 96) 
s1.welcome()
print(s1.get_marks())

""" STATIC METHODS """
class Car:
    @staticmethod #decorator
    def car_name():
        print("Mercedes Benz")

c1 = Car()
c1.car_name()

"""del keyword - used to delete object properties or object itself.
 del s1.name
 del s1 """
s2 = Student("Rohan",89)
print(s2.name,s2.marks)
del s2

"""OOPconcepts:
# Abstraction - hiding the class implementation details and only showing the essential features to the user.
# Encapsulation - wrapping of data and methods in a single unit(object).
# Inheritance - when one class(child/derived) derives the properties & methods of another class(parent/base).
# Types of Inheritance:- 
1. single inheritance """
class Cars:
    @staticmethod
    def start():
        print("car started..")
    def stop():
        print("car stopped.")

class ToyotaCar(Cars):
    def __init__(self, brand):
        self.brand = brand

car1 = ToyotaCar("fortuner")
print(car1.start())

"""2. Multi-level inheritance """

class Fortuner(ToyotaCar):
    def __init__(self, type):
        self.type = type

car2 = Fortuner("Petrol")
car2.start()
print(car2.type)

"""3. Multiple Inheritance"""

"""super method super().__init__() used to access methods of the parent class."""

class X:
    def __init__(self,name):
        self.name = name

class Y(X):
    def __init__(self,age,name):
        self.age = age
        super().__init__(name)

x1 = Y(23,"Richa")
print(x1.age,x1.name)

"""Private(like) attributes & methods
#private attributes & methods are meant to be used only within the class 
and are not accessible from outside the class.
# by adding underscore(__) we can make methods to be private """
class A:
    def __init__(self, acc_no, acc_pass):
        self.acc_no = acc_no
        self.__acc_pass = acc_pass #private

"""CLASS METHOD is bound to the class & receive the class 
as an implicit first argument."""
"""class Student:
       @classmethod   decorator
       def college(cls):
            pass """

class Person:
    name = "anonymmous"

    # def changeName(self,name):
      #  Person.name = name      #1st way
      #  self.__class__.name = name # another way

    @classmethod
    def changeName(cls, name):
        cls.name = name

p1 = Person()
p1.changeName("rahul")
print(p1.name)
print(Person.name)

"""Property: we use property decorator on ant method in the class to use the method as a property."""

class Percentages:
    def __init__(self, phy, chem , maths):
        self.phy = phy
        self.chem = chem
        self.maths = maths

    @property
    def percentage(self):
        return str((self.phy+self.chem+self.maths)/3) + "%"
    
stu1 = Percentages(98,97,99)
print(stu1.percentage)

stu1.phy = 86
print(stu1.percentage)


"""
#Polymprphism: Operator Overloading
 When the same operator is allowed to have different meaning according to the context.
 Operators & Dunder functions
 a+b #additon a.__add__(b)
 print(1+2) #sum
 print("Diksha"+"Chouhan") #concatenate
 print([1,2,3]+[4,5,6]) #merge
 a-b #subtraction  a.__sub__(b)
 a*b #multiplication a.__mul____(b)
 a/b #division a.__truediv____(b)
 a%b #modulo a.__mod____(b)          """ 

class Complex:
    def __init__(self,real, img):
        self.real = real
        self.img = img

    def showNumber(self):
        print(self.real,"i +", self.img,"j")

    def __add__(self, num2): #added dunder function
        newReal = self.real + num2.real
        newImg = self.img + num2.img
        return Complex(newReal,newImg)
    
    def __sub__(self, num2): #added dunder function
        newReal = self.real - num2.real
        newImg = self.img - num2.img
        return Complex(newReal,newImg)

num1= Complex(1,3)
num1.showNumber()

num2 = Complex(4,6)
num2.showNumber()

num3 =num1 + num2
num3.showNumber()

num4 = num3 - num2
num4.showNumber()