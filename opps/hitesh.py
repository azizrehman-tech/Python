# class chai:
#     pass
# class coffee:
#     pass
# giinger=chai()
# print(type(giinger))
# print(type(giinger) is chai)



#Second lec
# class chai:
#     origin="Pakistan"
# print(chai.origin)
# hi=chai()
# chai.origin="India"
# print(hi.origin)
# print(chai.origin)
# chai.is_hot=False
# print(chai.is_hot)
# masala=chai()
# masala.flvour="spicy"
# print(masala.flvour)




# class chai:
#     temperature="hot"
#     strength="strong"
# s1=chai()
# print(s1.temperature)
# cutting=chai()
# cutting.temperature="Cold"
# cutting.cup="small"
# print(cutting.temperature)
# print(s1.temperature)
# print(cutting.cup)
# print(chai.temperature)

# del cutting.temperature
# del cutting.cup
# print(cutting.temperature)
# print(cutting.cup)


#self Argument:
# class Chaicup:
#     size = 150 #ml

#     def describe(self):
#         return f"A {self.size}ml chai cup"
    

# cup = Chaicup()
# print(cup.describe())
# print(Chaicup.describe(cup))

# cup_two = Chaicup()
# cup_two.size = 100
# print(Chaicup.describe(cup_two))


# class BaseChai:
#     def __init__(self, type_):
#         self.type = type_

#     def prepare(self):
#         print(f"Preparing {self.type} chai....")

# class MasalaChai(BaseChai):
#     def add_spices(self):
#         print("Adding cardamom, ginger, cloves.")


# class ChaiShop:
#     chai_cls = BaseChai

#     def __init__(self):
#         self.chai = self.chai_cls("Regular")

#     def serve(self):
#         print(f"Serving {self.chai.type} chai in the shop")
#         self.chai.prepare()

# class FancyChaiShop(ChaiShop):
#     chai_cls = MasalaChai


# shop = ChaiShop()
# fancy = FancyChaiShop()
# shop.serve()
# fancy.serve()
# fancy.chai.add_spices()


# class ChaiOrder:
#     def __init__(self, tea_type, sweetness, size):
#         self.tea_type = tea_type
#         self.sweetness = sweetness
#         self.size = size

#     @classmethod
#     def from_dict(cls, order_data):
#         return cls(
#             order_data["tea_type"],
#             order_data["sweetness"],
#             order_data["size"],
#         )
    
#     @classmethod
#     def from_string(cls, order_string):
#         tea_type, sweetness, size = order_string.split("-")
#         return cls(tea_type, sweetness, size)
    
# class ChaiUtils:
#     @staticmethod
#     def is_valid_size(size):
#         return size in ["Small", "Medium", "Large"]


# print(ChaiUtils.is_valid_size("Medium"))

# order1 = ChaiOrder.from_dict({"tea_type": "masala", "sweetness": "medium", "size":"Large"})

# order2 = ChaiOrder.from_string("Ginger-Low-Small")

# order3 = ChaiOrder("Large", "Low", "Large")

# print(order1.__dict__)
# print(order2.__dict__)
# print(order3.__dict__)

# class Laptop:
#     name="unknown"
#     def __init__(self,name,price):
#         self.name=name
#         self.price=price
    
#     def detail(self):
#         return f"Name:{self.name}, Price:{self.price}"
    
#     @classmethod
#     def change_name(cls,new_name):
#         cls.name=new_name

#     @staticmethod
#     def is_expensive(price):
#         return price > 1000
# object=Laptop("HP",1000)   
# Laptop.change_name("Dell")
# object.change_name("Dell")
# Laptop.is_expensive(50000)
# object.is_expensive(50000)
# print(object.detail())

# class Car:
#     total_cars = 0
#     def __init__(self,model,price,mileage):
#         self.model=model
#         self.price=price
#         self.mileage=mileage
#         self.__class__.count()
       

#     def car_info(self):
#         return f"Model:{self.model}, Price:{self.price}, Mileage:{self.mileage}"
    
#     @classmethod
#     def count(cls):
#         cls.total_cars+=1
#     @staticmethod
#     def is_luxury(price):
#         return 5,000,000

# c1 = Car("Civic", 4500000, 15)
# c2=Car("Hydrib car",50000000,45)
# print(Car.total_cars)


# class BankAccount:
#     bank_name = "National Bank"
#     def __init__(self,account_number,owner,balance=0.0):
#         self.accont_number=account_number
#         self.owner=owner
#         self.balance=balance
    
#     def deposit(self,amount):
#             if BankAccount.validate_amount(amount)>0:
#                 self.balance+=amount
#             else:
#                 print("Enter Amount greater than 0")

#     def withdraw(self,amount):
#        if BankAccount.validate_amount(amount) > 0 and amount <= self.balance:
#             self.balance-=amount
#        else:
#             print("Insufficent Amount")
#     @classmethod
#     def change_bank_name(cls,new_name):
#         cls.bank_name=new_name
#     @staticmethod
#     def validate_amount(amount):
#         return amount > 0


# acc1 = BankAccount("123", "Yuri", 5000)

# acc1.deposit(2000)
# acc1.withdraw(1000)

# BankAccount.change_bank_name("Habib Bank")

# print(acc1.balance) 
# print(BankAccount.bank_name)


        

    

