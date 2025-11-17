#Create a student class that takes name & marks of 3 subjects as arguments in constructor. Then create method to print the average.

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    def cal_avg(self):
        sum= 0
        for val in self.marks:
            sum+= val
        print("Hi", self.name,"your avg score is: ", sum/3)

    
s1 = Student("Shreya", [78,89,97])
s1.cal_avg()

# Create Account class with 2 attributes - balance & account no.
#create methods for debit, credit & printing the balance.

class Account:
    def __init__(self,balance, account_no):
        self.balance = balance
        self.account_no = account_no
    
    def debit(self, amount):
        self.balance -= amount
        print("Rs.", amount, "was debited from your account", self.account_no)
        print("total balance = ", self.get_balance())

    def credit(self, amount):
        self.balance+= amount
        print("Rs.",amount," was credited in your account",self.account_no)
        print("total balance = ", self.get_balance())

    def get_balance(self):
        return self.balance

acc1 = Account(10000, 12345)
acc1.debit(1000)
acc1.credit(500)


"""# Define a Circle class to create a circle woth radius r using the constructor.
Define an Area() method of the class which calculates the area of the circle.
Define a Perimeter() method of the class which allowes you to calculate the perimeter of the circle."""
class Circle:
    def __init__(self,radius):
        self.radius = radius

    def areaOfCircle(self):
        return (22/7) * self.radius ** 2
    
    def perimeter(self):
        return 2* (22/7)* self.radius

c1 = Circle(21)
print(c1.areaOfCircle())
print(c1.perimeter())


"""Define an Employee class with attributes role, department & salary.
This class also has a showDetails() method.
Create and Engineer class that inherits properties from Employee & """

class Employee:
    def __init__(self, role, department, salary):
        self.role = role
        self.department = department
        self.salary = salary

    def showDetails(self):
        print("role =", self.role,"\ndepartment =", self.department,"\nsalary =", self.salary)

class Engineer(Employee):
    def __init__(self, name, age):
        self.name = name
        self.age = age
        super().__init__("Engineer", "IT", "75,000")

e1 = Engineer("Diksha", 24)
e1.showDetails()     


""" Create a class called Order which store item & its price.
Use Dunder function __gt__() tp convey that:
    order1 > order2 if price of oder1 > price of order2   """

class Order:
    def __init__(self, item, price):
        self.item = item
        self.price = price

    def __gt__(self,oder2):
        return self.price> odr2.price

odr1 = Order("chips", 20)
odr2 = Order("kurkure", 10)

print(odr1>odr2)