# class Chai:
#     pass
# class timePass:
#   pass  
# print(type(Chai))
# ginger_tea=Chai()
# print(type(ginger_tea))
# print(type(ginger_tea) is Chai)
# print(type(ginger_tea)is timePass)
# class Student:
#   name="Aziz"
#   age=20
# s1=Student()
# print(type(Student))
# print(type(Student) is object)
# print(type(Student) is Student)
# print(Student.name)
# print(Student.age)
# class Car:
#   color="Red"
#   price=1000000
#   model="mercedes"
# car1=Car()
# print(type(Car))
# print(car1.color)
# print(car1.price)
# print(car1.model)
# class Student:
#   college_name="Comsat University"
#   def __init__(self,age,marks,name="Aziz"):
#     self.name=name
#     self.marks=marks
#     self.age=age
#   def welcome(self):
#     print("Welcome to OOP, ",self.name)
#   def get_marks(self):
#     return self.marks
   
# name=input("Enter your name: ")
# marks=int(input("Enter your marks: "))
# age=int(input("Enter your age: "))
# s=Student(age,marks,name)
# print("Age: ",s.age,"Name: ",s.name,"Marks: ",s.marks)
# s.welcome()
# print("Marks: ",s.get_marks())
# print("College Name: ",s.college_name)
# print("College Name: ",Student.college_name)

# class Student:
  
#   def __init__(self,name,marks):
#     self.name=name
#     self.marks=marks
#   def get_average(self):
#     return sum(self.marks)/len(self.marks)
  
# marks=[]
# name=input("Enter your name: ")
# number=int(input("Enter number of subjects: "))
# for i in range(1,number+1):
#   mark=int(input(f"Enter the {i} subject marks: "))
#   marks.append(mark)
# s=Student(name,marks)
# print("Name: ",s.name,"Marks: ",s.marks)
# print("Average Marks: ",s.get_average())

# class BankAccount:
#   def __init__(self,account_number,balance=0):
#     self.account_number=account_number
#     self.balance=balance
#   def deposit(self):
#     amount=int(input("enter the amount to deposit:"))
#     if(amount>0):
#       self.balance+=amount
#       print("New balance:",self.get_balance())
#     else:
#       print("Invalid amount.")
#   def withdraw(self):
#     amount=int(input("enter the amount to withdraw:"))
#     if(amount>0 and amount<=self.get_balance()):
#       self.balance-=amount
#       print("You withdraw :",amount)
#       print("Remaining amount: ",self.get_balance())
#     else:
#       print("Invalid amount or insufficient balance.")
#   def get_balance(self):
#     return self.balance
# account_number=input("Enter your account number:")
# b=BankAccount(account_number)
# while True:
#   print("1. Deposit")
#   print("2. Withdraw")
#   print("3. Check Balance")
#   print("4. Exit")
#   choice=int(input("Enter your choice:"))
#   if(choice==1):
#     b.deposit()
#   elif(choice==2):
#     b.withdraw()
#   elif(choice==3):
#     print("Current balance:",b.get_balance())
#   elif(choice==4):
#     break
#   else:
#     print("Invalid choice. Please try again.")
# class Rectangle:
#   def __init__(self,length,width):
#     self.length=length
#     self.width=width
#   def area(self):
#     return self.length*self.width
#   def perimeter(self):
#     return 2*(self.length+self.width)
#   def get_length(self):
#     return self.length
#   def get_width(self):
#     return self.width
#   def set_length(length):
#     self.length=length
#   def set_width(width):
#     self.width=width
#   def display(self):
#     print("Length: ",self.length)
#     print("Width: ",self.width)
#     print("Area: ",self.area())
#     print("Perimeter: ",self.perimeter())
# length=int(input("Enter length of rectangle: "))
# width=int(input("Enter width of rectangle: "))
# r=Rectangle(length,width)
# r.display()

# New approach
# class Circle:
#   def __init__(self,radius):
#     self._radius=radius
#   @property
#   def radius(self):
#     return self._radius
#   @radius.setter
#   def radius(self,radius):
#     if radius>=0:
#       self._radius=radius
#     else:
#       raise ValueError("Radius cannot be negative")
#   @property
#   def area(self):
#     import math
#     return math.pi*self.radius**2
#   @property
#   def circumference(self):
#     import math
#     return 2*math.pi*self.radius
#   def __str__(self):
#     return f"Radius: {self.radius}\nArea: {self.area:.2f}\nCircumference: {self.circumference:.2f}"
   
# radius=float(input("Enter radius of circle: "))
# c=Circle(radius)
# # c.display()
# print(c)

# class BankAccount:
#     def __init__(self, account_number, balance=0.0):
#         self._account_number = account_number
#         self._balance = float(balance)

#     @property
#     def account_number(self):
#         return self._account_number

#     @property
#     def balance(self):
#         return self._balance

#     def deposit(self, amount):
#         if amount > 0:
#             self._balance += amount
#             print(f"Deposited: {amount:.2f}")
#             print(f"New Balance: {self.balance:.2f}")
#         else:
#             raise ValueError("Deposit amount must be positive")

#     def withdraw(self, amount):
#         if amount > 0 and amount <= self.balance:
#             self._balance -= amount
#             print(f"Withdrawn: {amount:.2f}")
#             print(f"Remaining Balance: {self.balance:.2f}")
#         else:
#             raise ValueError("Invalid amount or insufficient balance")

#     def __str__(self):
#         return f"BankAccount(account_number={self.account_number}, balance={self.balance:.2f})"


# # --- Menu Program ---
# account_number = input("Enter your account number: ")
# b = BankAccount(account_number)

# while True:
#     print("\n--- Bank Menu ---")
#     print("1. Deposit")
#     print("2. Withdraw")
#     print("3. Check Balance")
#     print("4. Exit")

#     choice = int(input("Enter your choice: "))

#     if choice == 1:
#         amt = float(input("Enter amount to deposit: "))
#         b.deposit(amt)
#     elif choice == 2:
#         amt = float(input("Enter amount to withdraw: "))
#         b.withdraw(amt)
#     elif choice == 3:
#         print(b)   # thanks to __str__
#     elif choice == 4:
#         print("Thank you for banking with us!")
#         break
#     else:
#         print("Invalid choice. Please try again.")


# class student:
#   def __init__(self,name,cgpa=0.0):
#     self.name=name
#     self.cgpa=cgpa 
#   @property
#   def name(self):
#     return self._name
#   @name.setter
#   def name(self,name):
#     self._name=name
#   @property
#   def cgpa(self):
#     return self._cgpa
#   @cgpa.setter
#   def cgpa(self,cgpa):
#     if 0<=cgpa<=4:
#       self._cgpa=cgpa
#     else:
#       raise ValueError("CGPA must be between 0 and 4")
#   @property
#   def grade(self):
#     if self.cgpa>=3.5:
#       return "A+"
#     elif self.cgpa>3.0:
#       return "A"
#     elif self.cgpa>2.5:
#       return "B"
#     elif self.cgpa>2.0:
#       return "C"
#     elif self.cgpa>1.5:
#       return "D"  
#     else:
#       return "F"
#   def __str__(self):
#     return f"Name: {self.name}\nCGPA: {self.cgpa}\nGrade: {self.grade}"
# name=input("Enter your name: ")
# cgpa=float(input("Enter your cgpa: "))
# s=student(name,cgpa)
# print(s)

# @static method or static variable
# class couter:
#     count=0
#     def __init__(self):
#         couter.count+=1
#     @staticmethod
#     def get_count():
#         return couter.count
# c1=couter()
# c2=couter()
# c3=couter()
# print(couter.get_count())
# print(c3.get_count())

# - and __ (underscore and double underscore)
# class Student:
#     def __init__(self, name, cgpa):
#         self.name = name
#         self.__cgpa = cgpa  # double underscore

# s = Student("Ali", 3.5)

# # print(s.__cgpa)   #  AttributeError
# print(s._Student__cgpa)  # ✅ Works (name mangled)


# class student:
#     def __init__(self,name):
#         self.name=name
# s1=student("Ali")
# print(s1.name)
# del s1
# print(s1)

#Public and Private Access Modifiers
# class Student:
#     def __init__(self, name, cgpa):
#         self.name = name          # Public attribute
#         self.__cgpa = cgpa       # Private attribute

#     def reset(self):
#         print(self.__cgpa)    # Reset private attribute
        
# s1=Student("Ali", 3.5)
# print(s1.name)          # Access public attribute
# print(s1.reset())

# class Person:
#     def __init__(self, name):
#         self.name = name  
#     def __hello(self):  # Private method
#         return f"Hello, {self.name}!"
#     def display(self):
#      return self.__hello()  # Accessing private method within the class
# p=Person("Aziz")
# print(p.display())
# # print(p.__hello())  # ❌ AttributeError 
  
    
    
#Inheritance
# class Car:
#     color="black"
#     def __init__(self,name):
#         self.name=name
#     @property
#     def name(self):
#         return self._name
#     @name.setter
#     def name(self,name):
#         self._name=name
#     @staticmethod
#     def start():
#         print("Car started")
#     @staticmethod
#     def stop():
#         print("Car stopped")
# class Toyata(Car):
#     def __init__(self,name,model):
#         super().__init__(name)
#         self.model=model
        
# class fortuner:
#     def __init__(self,type):
#       self.type=type
# car1=Toyata("Toyota Corolla","BMW")
# # print(car1.name)
# car1.start()
# name="Honda Civic"
# car2=Car(name)
# print(Car.color)
# print(car2.name)
  
  
  #multiple Inheritance
# class A:
#     VarA="Welcome to class A:"
# class B:
#     VarB="Welcome to class B:"
# class C(A,B):
#     VarC="Welcome to C:"
# s1=C()
# print(s1.VarA)
# print(s1.VarB)
# print(s1.VarC)
    
# @static method:
# it is inside the class and having no intersted in the instance variable and class variable

# def add(x, y):
#     return x + y

# print(add(2, 3))        # 5  (integers)
# print(add("Hi ", "Bestie")) # "Hi Bestie" (strings)
# print(add([1, 2], [3]))     # [1, 2, 3] (lists)

# class Number:
#   def __init__(self,real,imag):
#     self.real=real
#     self.imag=imag
#   def display(self):
#     print(f"{self.real}i + {self.imag}j")
#   def __add__(self,num2):
#     newReal=self.real + num2.real
#     newImag=self.imag + num2.imag
#     return Number(newReal,newImag)
# num1=Number(1,2)
# num1.display()
# num2=Number(3,2)
# num2.display()
# print("------------")
# num3=num1+num2
# num3.display()

# Practice Question
# class Circle:
#   def __init__(self,radius):
#     self.radius=radius
#   @property
#   def area(self):
#     import math
#     return math.pi*self.radius**2
#   @property
#   def perimeter(self):
#     import math
#     return 2*math.pi*self.radius
#   def display(self):
#     print("Radius :",self.radius)
#     print("Area:",self.area)
#     print("Perimeter :",self.perimeter)
# c1=Circle(4)
# c1.display()

# class Employee:
#   def __init__(self,role,depart,salary):
#     self.role=role
#     self.depart=depart
#     self.salary=salary
#   def showDetail(self):
#     print("role =",self.role)
#     print("dapart =",self.depart)
#     print("salary =",self.salary)
# class Engineer(Employee):
#   def __init__(self,name,age):
#     self.name=name
#     self.age=age
#     super().__init__("finance","IT",6000)
#   def showDetail(self):
#     print("Name =",self.name)
#     print("Age =",self.age)
#     super().showDetail()
# eng1=Engineer("Aziz",23)
# eng1.showDetail()


# class Employee:
#     def __init__(self, role, depart, salary):
#         self.role = role
#         self.depart = depart
#         self.salary = salary

#     def showDetail(self):
#         print("role =", self.role)
#         print("depart =", self.depart)
#         print("salary =", self.salary)


# class Engineer(Employee):
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#         super().__init__("Engineer", "IT", 6000)

#     def showDetail(self):
#         print("name =", self.name)
#         print("age =", self.age)
#         super().showDetail()


# class Manager(Employee):
#     def __init__(self, name, team_size):
#         self.name = name
#         self.team_size = team_size
#         super().__init__("Manager", "HR", 9000)

#     def showDetail(self):
#         print("name =", self.name)
#         print("team size =", self.team_size)
#         super().showDetail()


# class Intern(Employee):
#     def __init__(self, name, duration):
#         self.name = name
#         self.duration = duration  # months
#         super().__init__("Intern", "Training", 2000)

#     def showDetail(self):
#         print("name =", self.name)
#         print("internship duration =", self.duration, "months")
#         super().showDetail()


# # Create objects
# eng1 = Engineer("Aziz", 23)
# mgr1 = Manager("Sara", 10)
# intern1 = Intern("Ali", 6)

# # Show details
# print("---- Engineer ----")
# eng1.showDetail()

# print("\n---- Manager ----")
# mgr1.showDetail()

# print("\n---- Intern ----")
# intern1.showDetail()


# class Employee:
#     def __init__(self, role, depart, salary):
#         self.role = role
#         self.depart = depart
#         self.salary = salary

#     def showDetail(self):
#         print("role =", self.role)
#         print("depart =", self.depart)
#         print("salary =", self.salary)


# class Engineer(Employee):
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#         super().__init__("Engineer", "IT", 6000)

#     def showDetail(self):
#         print("name =", self.name)
#         print("age =", self.age)
#         super().showDetail()


# class Manager(Employee):
#     def __init__(self, name, team_size):
#         self.name = name
#         self.team_size = team_size
#         super().__init__("Manager", "HR", 9000)

#     def showDetail(self):
#         print("name =", self.name)
#         print("team size =", self.team_size)
#         super().showDetail()


# class Intern(Employee):
#     def __init__(self, name, duration):
#         self.name = name
#         self.duration = duration  # months
#         super().__init__("Intern", "Training", 2000)

#     def showDetail(self):
#         print("name =", self.name)
#         print("internship duration =", self.duration, "months")
#         super().showDetail()


# # ====== Taking Input from User ======
# employees = []

# n = int(input("How many employees do you want to enter? "))

# for i in range(n):
#     print(f"\nEntering details for Employee {i+1}:")
#     emp_type = input("Enter type (Engineer/Manager/Intern): ").strip().lower()

#     if emp_type == "engineer":
#         name = input("Enter engineer's name: ")
#         age = int(input("Enter engineer's age: "))
#         employees.append(Engineer(name, age))

#     elif emp_type == "manager":
#         name = input("Enter manager's name: ")
#         team_size = int(input("Enter team size: "))
#         employees.append(Manager(name, team_size))

#     elif emp_type == "intern":
#         name = input("Enter intern's name: ")
#         duration = int(input("Enter internship duration (months): "))
#         employees.append(Intern(name, duration))

#     else:
#         print(" Invalid type, skipping...")

# # ====== Display All Employees ======
# print("\n===== All Employees =====")
# for emp in employees:
#     emp.showDetail()
#     print()


# class Order:
#   def __init__(self,item,price):
#     self.item=item
#     self.price=price
    
#   def __gt__(self,ord2):
#     return self.price>ord2.price
    
# ord1=Order("tea",50)
# ord2=Order("lays",80)
# print(ord1>ord2)

# class Student:
#   def __init__(self,name,age,marks):
#     self.name=name
#     self.age=age
#     self.marks=marks
#   def info(self):
#     return f"Name: {self.name}, Age: {self.age}, Marks: {self.marks}"
# s1=Student("Aziz",20,85)
# print(s1.info())
  
# class Car:
#   def __init__(self,brand,speed):
#     self.brand=brand
#     self.speed=speed
#   def info(self):
#     return f"Brand: {self.brand}, Speed: {self.speed+10} km/h"
# car1=Car("Toyota",20)    
# car2=Car("Toyota",30) 
# print(car1.info())
# print(car2.info())

# class BankAccount:
#   def __init__(self,balance):
#     self.__balance=balance
    
    
#   def deposit(self, amount):
#     if amount > 0:
#         self.__balance += amount
#         print(f"Deposited: {amount:.2f}")
#         print(f"New Balance: {self.__balance:.2f}")
#     else:
#         raise ValueError("Deposit amount must be positive")
    
#   def withdraw(self,amount):
#     if amount>0 and amount <=self.__balance:
#       self.__balance-=amount
      
#       print(f"Withdrawn: {amount:.2f}")
#       print(f"Remaining Balance: {self.__balance:.2f}")
#     else:
#         raise ValueError("Invalid amount or insufficient balance")
#   @property
#   def balance(self):
#     return self.__balance
      
# b1=BankAccount(500)
# b1.deposit(500)
# b1.withdraw(250)
# print("Balance:",b1.getbalance)
      
# class Person:
#   def __init__(self,name,age):
#     self.name=name
#     self.age=age
#   def info(self):
#     return f"Hi I am {self.name},{self.age} year old."  
  
# class Student(Person):
#   def __init__(self,name,age,grade):
#     super().__init__(name,age)
#     self.grade=grade
#   def info(self):
#     return f"Hi I am {self.name},{self.age} year old and my grade is {self.grade}." 
# s1=Person("Aziz",20)
# s2=Student("khadija",20,"A")
# print(s1.info())
# print(s2.info())

# class Rectangle:
#   def __init__(self,length,width):
#     self.length=length
#     self.width=width
    
#   def area(self):
#     return self.length*self.width
  
# class Circle:
#   def __init__(self,radius):
#     self.radius=radius
    
#   def area(self):
#     import math
#     return math.pi*self.radius**2
# r1=Rectangle(2,5)
# r2=Circle(5)
# print(r1.area())
# print(r2.area())
# shapes = [Rectangle(2, 5), Circle(5)]
# for shape in shapes:
#     print(f"Area: {shape.area():.2f}")

# class BankAccount:
#   total_accounts=0
#   def __init__(self,balance):
#     self.balance=balance
#     BankAccount.total_accounts+=1
#   def withdraw(self,amount):
#     if amount>0 and amount<=self.balance:
#       self.balance-=amount
#       print(f"Withdrawn: {amount:.2f}")
#       print(f"Remaining Balance: {self.balance:.2f}")
#     else:
#         raise ValueError("Invalid amount or insufficient balance")
#   def deposit(self,amount):
#     if amount > 0:
#         self.balance += amount
#         print(f"Deposited: {amount:.2f}")
#         print(f"New Balance: {self.balance:.2f}")
#     else:
#         raise ValueError("Deposit amount must be positive")
#   @classmethod
#   def get_total_accounts(cls):
#     return cls.total_accounts
# b1=BankAccount(500)
# b2=BankAccount(1000)
# print(BankAccount.get_total_accounts())
# b1.deposit(500)
# b2.withdraw(200)
