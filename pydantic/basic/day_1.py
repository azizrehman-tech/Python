from pydantic import BaseModel
# class user(BaseModel):
#     name:str
#     age:int

# user1 = user(name="John", age=30)
# print(user1.name)
# print(user1.age)
# user2 = user(name="Jane", age="25")
# print(user2.name)
# print(user2.age)

# class user(BaseModel):
#     id:int 
#     name:str
#     is_acitve:bool

# input_data = {
#     "id": 1,
#     "name": "John",
#     "is_acitve": True
# }

# user1 = user(**input_data)
# print(user1)
class product(BaseModel):
    id:int 
    name:str
    price:float
    is_stock:bool=True

user=product(id=1, name="Laptop", price=999.99)
user2=product(id=2, name="Phone", price=499.99, is_stock=False)
print(user2)
