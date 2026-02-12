# class Car:
#     wheel=4
#     def __init__(self,make,model,year):
#         self.make=make
#         self.model=model
#         self.year=year
        
#     def display(self):
#         print(f"Make:{self.make}, Model:{self.model}, Year:{self.year},{self.wheel}")

# car=Car("Toyota","Civic",2021)
# car.display()
# car1=Car("BMW","BMW1",2019)
# car1.display()
# print(Car.wheel)
# class Person:
#     def __init__(self,name,age):
#         self.__name=name
#         self.__age=age
        
#     def get_name(self):
#         return self.__name
    
#     def set_name(self,name):
#         self.__name=name
        
#     def get_age(self):
#         return self.__age
    
#     def set_age(self,age):
#         if age > 0:
#             self.__age=age
#         else:
#             print("Invalid age...")

# p1=Person("Aziz",23)
# print(p1.get_name()," ",p1.get_age())
# p1.set_name("Sohail")
# p1.set_age(25)
# print(p1.get_name()," ",p1.get_age())

# class Vehicle:
#     def __init__(self,brand,model):
#         self.brand=brand
#         self.model=model
    
#     def info_show(self):
#         print(f"Brand:{self.brand}, Model:{self.model}")

# class Car(Vehicle):
#     def __init__(self,brand,model,year):
#         super().__init__(brand,model)
#         self.year=year
    
#     def info_show(self):
     
#         print(f"{super().info_show()} Year:{self.year}")
#         # print(f"Brand:{self.brand}, Model:{self.model}, Year:{self.year}")

# car=Car("Toyota","Civic",2021)
# car.info_show()
# vehicle=Vehicle("Honda","Accord")
# vehicle.info_show()

# class Shape:
#     def method_area(self):
#         print("Area not defined for Shape")

# class Circle(Shape):
#     def __init__(self, radius):
#         self.radius = radius
        
#     def method_area(self):
#         area = 3.14 * self.radius * self.radius
#         print("Area of Circle:", area)

# class Rectangle(Shape):
#     def __init__(self, length, width):
#         self.length = length
#         self.width = width
        
#     def method_area(self):
#         area = self.length * self.width
#         print("Area of Rectangle:", area)


# a = Circle(5)
# a.method_area()

# b = Rectangle(4, 6)
# b.method_area()

# vehicles = [Circle(7), Rectangle(3, 8)]
# for v in vehicles:
#     v.method_area()
# from abc import ABC, abstractmethod
# class Vehicle(ABC):
#     @abstractmethod
#     def start(self):
#         pass
    
#     @abstractmethod
#     def stop(self):
#         pass
    
# class Car(Vehicle):
#     def start(self):
#         print("Car started")
#     def stop(self):
#         print("Car stopped")
        
# class Bike(Vehicle):
#     def start(self):
#         print("Bike started")
#     def stop(self):
#         print("Bike stopped")
        
        
# vehicles=[Car(),Bike()]
# for v in vehicles:
#     v.start()
#     v.stop()

# from abc import ABC, abstractmethod

# class Shape(ABC):   # Abstract Class

#     def __init__(self, color):
#         # Constructor (YES, abstract classes can have constructors)
#         self.color = color

#     @abstractmethod
#     def area(self):
#         """Abstract method — must be overridden"""
#         pass

#     @abstractmethod
#     def perimeter(self):
#         """Another abstract method"""
#         pass

#     def describe(self):  
#         # Normal method with body (YES, allowed!)
#         print(f"This is a {self.color} shape.")

# # ------------------ CHILD CLASSES ------------------

# class Circle(Shape):
#     def __init__(self, radius, color):
#         super().__init__(color)
#         self.radius = radius

#     def area(self):
#         return 3.14 * self.radius * self.radius

#     def perimeter(self):
#         return 2 * 3.14 * self.radius

# class Rectangle(Shape):
#     def __init__(self, length, width, color):
#         super().__init__(color)
#         self.length = length
#         self.width = width

#     def area(self):
#         return self.length * self.width

#     def perimeter(self):
#         return 2 * (self.length + self.width)

# # ------------------ TESTING ------------------

# shapes = [
#     Circle(5, "Red"),
#     Rectangle(4, 6, "Blue")
# ]

# for s in shapes:
#     s.describe()
#     print("Area:", s.area())
#     print("Perimeter:", s.perimeter())
#     print()



# class BankAccount:
    
#     def __init__(self,balance):
#         self.__balance=balance
    
#     def deposit(self,amount):
#         if amount >0:
#             self.__balance +=amount
#             print(f"Deposited: {amount}")
#         else:
#             print("Invalid deposit amount...")
            
#     def withdraw(self,amount):
#         if 0 < amount <= self.__balance:
#             self.__balance-=amount
#             print(f"Withdrew: {amount}")
#         else:
#             print("Invalid withdraw amount or insufficient balance...")
    
#     @property
#     def balance(self):
#         return self.__balance
    
#     @balance.setter
#     def balance(self,amount):
#         if amount >=0:
#             self.__balance=amount
#         else:
#             print("Invalid balance amount...")
            
# acc = BankAccount(500)

# acc.deposit(200)
# acc.withdraw(100)

# print(acc.balance)

# acc.balance = 900
# print(acc.balance)

# acc.balance = -50 
            
            
        
# class Student:
    
#     def __init__(self,name,mark):
#         self.__name=name  
#         self.__mark=mark  
    
#     def info_show(self):
#         print(f"Name:{self.name}, mark:{self.mark}")
        
#     @property
#     def name(self):
#         return self.__name
    
#     @name.setter
#     def name(self,name):
#         self.__name=name
    
#     @property
#     def mark(self):
#         return self.__mark
    
#     @mark.setter
#     def mark(self,mark):
#         if mark >0 and mark<=100:
#             self.__mark=mark
#         else:
#             print("Invalid input!")

# s=Student("Aziz",89)
# s.name
# s.name="Sohail"
# print(s.name)
# s.info_show()

# class Car:
#     def __init__(self, speed=0):
    
#         self.__speed = speed


#     @property
#     def speed(self):
#         return self.__speed

   
#     @speed.setter
#     def speed(self, value):
#         if 0 <= value <= 200:
#             self.__speed = value
#             print(f"Speed set to {self.__speed} km/h")
#         else:
#             print("Invalid speed! Must be between 0 and 200 km/h.")



# car = Car()

# car.speed = 150  
# print(car.speed)

# car.speed = -10   
# car.speed = 250  

# car.speed = 200   
# print(car.speed)

# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def __str__(self):
#         return f"{self.name}, Age: {self.age}"

#     def __repr__(self):
#         return f"Person({self.name}, {self.age})"

# p = Person("Yuri", 18)
# print(p)      # __str__ → Yuri, Age: 18
# p             # __repr__ → Person(Yuri, 18)
# repr(p)        # __repr__ → Person(Yuri, 18)


# class Book:
#     def __init__(self,title,author,page):
#         self.title=title
#         self.author=author
#         self.page=page
#     def __len__(self):
#         return self.page
    
#     def __str__(self):
#         return f"Title:{self.title}, Author:{self.author}, Pages:{self.page}"
    
#     def __add__(self,other):
#         return self.page + other.page
    
    
# b1 = Book("Book1", "Author1", 100)
# b2 = Book("Book2", "Author2", 150)
# print(b1)         
# print(len(b1))    
# print(b1 + b2)

# class CPU:
#     def process(self):
#         print("Processing data...")
        
# class RAM:
#     def load(self):
#         print("Loading data into RAM...")
        
# class Computer:
    
#     def __init__(self):
#         self.cpu=CPU()
#         self.ram=RAM()
        
#     def operate(self):
#         self.cpu.process()
#         self.ram.load()
#         print("Computer is operating...")
# c=Computer()
# c.operate()
        
# class Father:
#     def skills(self):
#         print("Gardening, Programming")
# class Mother(Father):
#     def skills(self):
#         print("Cooking, Art")
#         super().skills()
# class Child(Father,Mother):
#     def skills(self):
#         print("Child skills")
#         super().skills()
# c=Child()
# c.skills()

# class Father:
#     def skills(self):
#         print("Gardening, Programming")

# class Mother:
#     def skills(self):
#         print("Cooking, Art")

# class Child(Father, Mother):
#     def skills(self):
#         print("Child skills:")
#         Mother.skills(self)
#         Father.skills(self)
#         super().skills()   

# # Test
# c = Child()
# c.skills()


# class Shape:
#     def area(self):
#         raise NotImplementedError("Subclass must implement area()")

# class Circle(Shape):
#     def __init__(self, radius):
#         self.radius = radius

#     def area(self):
#         return 3.14 * self.radius * self.radius

# class Rectangle(Shape):
#     def __init__(self, width, height):
#         self.width = width
#         self.height = height

#     def area(self):
#         return self.width * self.height


# def print_area(shape):
#     print(shape.area())


# shapes = [Circle(5), Rectangle(4,6)]
# for s in shapes:
#     print_area(s)

# class Student:
#     def __init__(self, name, age, score):
#         self.name = name
#         self.age = age
#         self.score = score
    
#     def calculate_grade(self):
#         if self.score >= 90:
#             return "A"
#         elif self.score >= 80:
#             return "B"
#         elif self.score >= 70:
#             return "C"
#         elif self.score >= 60:
#             return "D"
#         else:
#             return "F"
    
#     def is_passing(self):
#         return self.score >= 60
    
#     def improve_score(self, points):
#         self.score += points
#         return f"{self.name}'s new score: {self.score}"

# # Create students
# ali = Student("Ali", 20, 85)
# sara = Student("Sara", 19, 92)

# print(ali.calculate_grade())      # B
# print(sara.is_passing())          # True
# print(ali.improve_score(10))      # Ali's new score: 95
# print(ali.calculate_grade())      # A

# class Student:
#     total_students = 0  # Class attribute (shared)
    
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#         Student.total_students += 1  # Increment for each student
    
#     @classmethod
#     def get_total_students(cls):
#         return f"Total students: {cls.total_students}"

# # Create students
# s1 = Student("Ali", 20)
# print(Student.total_students)  # 1

# s2 = Student("Sara", 19)
# print(Student.total_students)  # 2

# s3 = Student("Ahmed", 21)
# print(Student.get_total_students())  # Total students: 3

# class Dog:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
    
#     def __repr__(self):
#         return f"Dog('{self.name}', {self.age})"
    
#     def __str__(self):
#         return f"{self.name}, {self.age} years old"

# my_dog = Dog("Buddy", 3)
# print(my_dog)        # Buddy, 3 years old (__str__)
# print(repr(my_dog))  # Dog('Buddy', 3) (__repr__)

# class Playlist:
#     def __init__(self,name):
#         self.name=name
#         self.songs=[]
    
#     def add_song(self,song):
#         self.songs.append(song)
#     def __len__(self):
#         return len(self.songs)
#     def __str__(self):
#         return f"Playlist: {self.name}, Songs: {', '.join(self.songs)}"

# my_playlist=Playlist("My Favorites")
# my_playlist.add_song("Song1")
# my_playlist.add_song("Song2")
# print(len(my_playlist))
# print(my_playlist)
    
# Base class
# class User:
#     def __init__(self, name, email):
#         self.name = name
#         self.email = email
    
#     def get_info(self):
#         return f"{self.name} ({self.email})"

# # Student inherits from User
# class Student(User):
#     def __init__(self, name, email, student_id):
#         super().__init__(name, email)
#         self.student_id = student_id
#         self.courses = []
    
#     def enroll(self, course):
#         self.courses.append(course)
#         return f"{self.name} enrolled in {course}"
    
#     def get_info(self):
#         base_info = super().get_info()
#         return f"Student: {base_info}, ID: {self.student_id}"

# # Teacher inherits from User
# class Teacher(User):
#     def __init__(self, name, email, subject):
#         super().__init__(name, email)
#         self.subject = subject
    
#     def get_info(self):
#         base_info = super().get_info()
#         return f"Teacher: {base_info}, Subject: {self.subject}"

# # Create users
# student = Student("Ali", "ali@email.com", "S101")
# teacher = Teacher("Mr. Khan", "khan@email.com", "Python")

# print(student.get_info())
# # Student: Ali (ali@email.com), ID: S101

# print(student.enroll("Python Programming"))
# # Ali enrolled in Python Programming

# print(teacher.get_info())
# Teacher: Mr. Khan (khan@email.com), Subject: Python

#***********Practice*************

# class Book:
#     def __init__(self,title,author,pages,prices):
#         self.title=title
#         self.author=author
#         self.pages=pages
#         self.prices=prices
    
#     def __str__(self):
#         return f"{self.title} by {self.author} ({self.pages} pages) -${self.prices}"
# b1=Book("Python","Aziz",200,15.5)
# print(b1)
# b2=Book("Data Science","Sohail",150,12.0)
# print(b2)
# b3=Book("C++","Haseeb",300,20.0)
# print(b3)

# class ChaiOrder:
#     def __init__(self,chai_type, size, price, customer_name):
#         self.chai_type = chai_type
#         self.size = size
#         self.price = price
#         self.customer_name = customer_name
        
#         if size.lower() =="small":
#             self.price=2.0
#         elif size.lower() =="medium":
#             self.price=3.0
#         elif size.lower() =="large":
#             self.price=4.0
#         else:
#             return "Invalid size"
#     def get_order_details(self):
#         return f"Order for {self.customer_name}: {self.size} {self.chai_type} chai - ${self.price}"
    
# order1 = ChaiOrder("Masala", "medium", 3.0, "Ali")
# print(order1.get_order_details())
            
# class Counter:
#     def __init__(self):
#         self.count=0
    
#     def increment(self):
#         self.count+=1
        
#     def decrement(self):
#         if self.count>0:
#             self.count-=1
    
#     def reset(self):
#         self.count=0
        
#     def get_count(self):
#         return self.count
    
    
# counter = Counter()
# counter.increment()
# counter.increment()
# print(counter.get_count())
# counter.decrement()
# print(counter.get_count())
    
# class Rectangle:
    
#     def __init__(self,width,length):
#         self.width=width
#         self.length=length
        
#     def area(self):
#         return self.length * self.width
    
#     def perimeter(self):
#         return 2*(self.length+self.width)
    
#     def is_square(self):
#         if self.length==self.width:
#             return True
#         else:
#             return False
#     def __str__(self):
#         return f"Area:{self.area()}, Perimeter:{self.perimeter()}, Is_square:{self.is_square()}"

# r1=Rectangle(5,5)
# print(r1)
# r2=Rectangle(10,5)
# print(r2)
# r3=Rectangle(8,8)
# print(r3)

# class Student:
#     total_student=0
    
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#         Student.total_student+=1
        
#     @classmethod
#     def get_student(cls):
#         return f"Total Student:{cls.total_student}"
    
# s1=Student("Aziz",23)
# s2=Student("Aziz",23)
# s3=Student("Aziz",23)
# s4=Student("Aziz",23)
# s5=Student("Aziz",23)
# print(Student.get_student())

#Intermediate
# class BankAccount:
#     def __init__(self,acc_holder,balance=0):
#         self.acc_holder=acc_holder
#         self.balance=balance
        
#     def deposit(self,amount):
#         if amount>0:
#             self.balance+=amount
#             print("Amount Deposit:",amount)
#         else:
#             print("Invalid amount!")
            
#     def withdraw(self,amount):
#         if amount>0 and amount <= self.balance:
#             self.balance-=amount
#             print("Withdraw Amount:",amount)
#         else:
#             print("Insufficent balance")
            
    
#     def get_balance(self):
#         return self.balance
    
#     def __str__(self):
#         return f"Account:{self.acc_holder} - Balance:{self.balance}"
    
# acc1=BankAccount("Aziz",500)
# acc1.deposit(500)
# print(acc1.get_balance())
# acc1.withdraw(1200)
# print(acc1)

# class ShoppingCart:
#     def __init__(self):
#         self.items = []   
#     def add_item(self, name, price):
#         self.items.append({"name": name, "price": price})

#     def remove_item(self, name):
#         for item in self.items:
#             if item["name"].lower() == name.lower():
#                 self.items.remove(item)
#                 return
#         print("Item not found")

#     def get_total(self):
#         return sum(item["price"] for item in self.items)

#     def __len__(self):
#         return len(self.items)

#     def __str__(self):
#         if not self.items:
#             return "Cart is empty"

#         result = "Shopping Cart:\n"
#         for item in self.items:
#             result += f"- {item['name']} : ${item['price']}\n"
#         return result



# cart = ShoppingCart()

# cart.add_item("Apple", 100)
# cart.add_item("Banana", 50)
# cart.add_item("Milk", 150)
# cart.add_item("Bread", 80)

# cart.remove_item("Banana")

# print(cart)             
# print("Total Items:", len(cart))  
# print("Total Price:", cart.get_total())


# class Money:
#     def __init__(self,amount):
#         self.amount=amount
#     def __add__(self,other):
#         return Money(self.amount + other.amount)
#     def __sub__(self,other):
#         return Money(self.amount - other.amount)
#     def __eq__(self,other):
#         return self.amount == other.amount
#     def __str__(self):
#         return f"${self.amount}"
# m1=Money(100)
# m2=Money(50)
# m3=m1 + m2
# print(m3)
# m4=m1 - m2
# print(m4)
# print(m1 == m2)
# print(m1)
        
# class Temperature:
#     def __init__(self,celsius):
#         self.celsius=celsius
    
#     def to_frienhit(self):
#         return (self.celsius *9/5)+32
#     def to_kelvin(self):
#         return self.celsius +273.15
#     def __str__(self):
#         return f"{self.celsius}°C = {self.to_frienhit()}°F = {self.to_kelvin()}K"
#     def __It__(self,other):
#         return self.celsius < other.celsius
#     def __gt__(self,other):
#         return self.celsius > other.celsius
    
# t1=Temperature(25)
# t2=Temperature(30)
# print(t1)
# print(t2)
# print(t1 < t2)
# print(t1 > t2)
    
        
# class Playlist:
#     def __init__(self,name):
#         self.name=name
#         self.songs=[]
#     def add_song(self,song):
#         self.songs.append(song)
#     def remove(self,song):
#         if song in self.songs:
#             self.songs.remove(song)
#         else:
#             print("Song not found")
    
#     def __len__(self):
#         return len(self.songs)
    
#     def __getitem__(self,index):
#         return self.songs[index]
#     def __str__(self):
#         return f"Playlist: {self.name}, Songs: {', '.join(self.songs)}, -->Total songs:{len(self.songs)}"
# my_playlist=Playlist("My Hits")
# my_playlist.add_song("Song1")
# my_playlist.add_song("Song2")
# print(len(my_playlist))
# print(my_playlist[0])
# print(my_playlist)
     
    
# class Animal:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
    
#     def speak(self):
#         return "Some sound"
    
#     def info(self):
#         return f"{self.name} is {self.age} years old"

# class Dog(Animal):
    
#     def speak(self):
#         return "Woof!"
#     def fetch(self):
#         return f"{self.name} is fetching the ball!"
    
# class Cat(Animal):
#     def speak(self):
#         return "Meow!"
    
#     def scratch(self):
#         return f"{self.name} is scratching!"
    
    
# cat=Cat("Kitty",3)
# dog=Dog("Buddy",5)
# print(cat.speak())
# print(dog.speak())
# print(dog.fetch())
# print(cat.scratch())
# print(dog.info())
# print(cat.info())
# animal=[cat,dog]
# for a in animal:
#     print(a.speak())
# animal=Animal("Generic",1)
# print(animal.speak())
# print(animal.info())

# class Vehicle:
    
#     def __init__(self,brand,model,year):
#         self.brand=brand
#         self.model=model
#         self.year=year
         
#     def get_info(self):
#         return f"Brand:{self.brand}, Model:{self.model}, Year:{self.year}"
    
#     def start(self):
#         return "Vehicle is starting..."
    
    
# class Car(Vehicle):
#     def __init__(self,brand,model,year,num_doors):
#         super().__init__(brand,model,year)
#         self.num_doors=num_doors
        
#     def get_info(self):
#         base_info=super().get_info()
#         return f"{base_info}, Doors:{self.num_doors}"
    
#     def start(self):
#         return f"{self.brand} {self.model} engine is starting..."
    
#     def honk(self):
#         return "Beep Beep!"

# class MotorCycle(Vehicle):
#     def __init__(self,brand,model,year,has_sidecar):
#         super().__init__(brand,model,year)
#         self.has_sidecar=has_sidecar
    
#     def start(self):
#         return f"{self.brand} {self.model} roaring to life..."
    
# car=Car("Toyota","Civic",2021,4)
# motorcycle=MotorCycle("Harley","Street 750",2019,False)
# print(car.get_info())
# print(car.start())
# print(car.honk())

# print(motorcycle.get_info())
# print(motorcycle.start())
# print(motorcycle.has_sidecar)
# print(super(MotorCycle,motorcycle).start())

# class CreditCard:
#     def __init__(self,holder_name,card_number,pin):
#         self.holder_name=holder_name
#         self._card_number=card_number
#         self.__pin=pin
#         self.balance=0
    
#     def verify_pin(self,pin):
#         if pin==self.__pin:
#             return True
#         else:
#             return False
        
#     def make_payment(self,amount,pin):
#         if self.verify_pin(pin):
#             self.balance += amount
#             return f"Payment of ${amount} successful"
#         else:
#             return "Invalid PIN. Payment failed."
# card=CreditCard("Aziz","1234-5678-9012-3456","4321")
# print(card.make_payment(100,"4321"))
# print(card.make_payment(100,"1234"))

# class Product:
#     def __init__(self,price):
#         self.__price=price
        
#     @property
#     def price(self):
#         return self.__price
    
#     @price.setter
#     def price(self,price):
#         if price >=0:
#             self.__price=price
#         else:
#             print("Invalid price")
#     @property
#     def discount(self):
#         return self.__price * 0.9
#     def apply_discount(self):
#         self.__price=self.discount
        
# product=Product(100)
# print(product.price)
# product.price=150
# print(product.price)
# print(product.discount)
    
# class User:
#     def __init__(self,username,email):
#         self.username=username
#         self.email=email
    
#     def get_info(self):
#         return f"Username:{self.username} , email:{self.email}"

# class Admin(User):
#     def __init__(self,username,email):
#         super().__init__(username,email)
#         self.permission=[]
        
#     def add_permission(self,perm):
#         self.permission.append(perm)
    
#     def get_info(self):
#         base_info=super().get_info()
#         return f"{base_info}, Permission:{','.join(self.permission) if self.permission else "None"}"
    
# class RegularUser(User):
#     def __init__(self,username,email,subcription):
#         super().__init__(username,email)
#         self.subcription=subcription
        
#     def get_info(self):
#         base_info=super().get_info()
#         return f"{base_info}, Subcription:{self.subcription}"
        
# admin=Admin("aziz","aziz@gmail.com")  
# admin.add_permission("read")
# admin.add_permission("write")

# print(admin.get_info())
# regular=RegularUser("sohail","sohail@gamil.com","Premium")
# print(regular.get_info())
# print(super(RegularUser,regular).get_info())

# Expert level
# class Student:
#     def __init__(self,name,age,score):
#         self.name=name
#         self.age=age
#         self.score=score
        
#     def calculate_grade(self):
#         if self.score >=90:
#             return "A"
#         elif self.score >=80:
#             return "B"
#         elif self.score >=70:
#             return "C"
#         elif self.score >=60:
#             return "D"
#         else:
#             return "F"
#     def is_passing(self):
#         return self.score >=60
    
#     def __str__(self):
#         status = "Pass" if self.is_passing() else "Fail"
#         return f"Name:{self.name}, Age:{self.age}, Score:{self.score}, Grade:{self.calculate_grade()},{status}"
    
# class StudentDatabase:
#     def __init__(self):
#         self.students=[]
    
#     def add_student(self,student:Student):
#         self.students.append(student)
    
#     def remove_student(self,name):
#         for student in self.students:
#             if student.name.lower()==name.lower():
#                 self.students.remove(student)
#                 return f"Student {name} removed."
#         return "Student Not found"
#     def find_student(self,name):
#         found=False
#         for student in self.students:
#             if student.name.lower()==name.lower():
#                 found=True
#                 return student
#         return "Student not found."
    
#     def high_score(self,threshold):
#         return [str(student) for student in self.students if student.score >=threshold]
    
#     def average_score(self):
#         if len(self.students)==0:
#             return 0
#         total=sum(student.score for student in self.students)
#         return total / len(self.students)
    
        
# db=StudentDatabase()
# db.add_student(Student("Aziz",23,85))
# db.add_student(Student("Sohail",22,92))
# db.add_student(Student("Haseeb",24,78))
# print(db.average_score())
# print(db.high_score(80))
# print(db.find_student("Sohail"))
# print(db.find_student("Ali"))
# print(db.remove_student("Haseeb"))
        
        
        
        
            
            
            
            
                
    