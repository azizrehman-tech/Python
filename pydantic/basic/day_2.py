from pydantic import BaseModel, Field,EmailStr,constr,field_validator,model_validator
from typing import Optional, Annotated
import re


# class Car(BaseModel):
#     user_id: int
#     items:list[str]
#     quatities:dict[str,int]
    
# class BlogPost(BaseModel):
#     title:str
#     content:str
#     image_url:Optional[str] = None

# blog_post = BlogPost(title="My First Blog Post", content="This is the content of my first blog post.")
# print(blog_post)
# car = Car(user_id=1, items=["apple", "banana"], quatities={"apple": 3, "banana": 5})
# print(car)
# car1=Car(user_id=5,items=["book","pen"],quatities={"book": 2, "pen": 10})

# from pydantic import BaseModel, Field, EmailStr, constr
# from typing import Optional

# class Employee(BaseModel):
#     int_id: int
#     name: str = Field(
#         ...,
#         min_length=3,
#         max_length=50,
#         description="Employee Name",
#         examples=["Aziz Rehman"]
#     )
#     department: Optional[str] = "General"
#     salary: float = Field(
#         ...,
#         gt=10000,
#         lt=1000000,
#         description="Employee Salary",
#     )

# class User(BaseModel):
#     email: EmailStr = Field(
#         ...,
#         description="User Email",
#         examples=["user@example.com"]
#     )
#     phone: constr(pattern=r'^\+\d{10,15}$') = Field(
#         ...,
#         description="User Phone Number",
#         examples=["+923001234567"]
#     )

# class Discount(BaseModel):
#     discount: float = Field(
#         ...,
#         gt=0,
#         lt=100,
#         description="Discount Percentage"
#     )

# emp1 = Employee(int_id=1, name="Aziz Rehman", department="IT", salary=50000)
# print(emp1)

# user1 = User(email="aziz@example.com", phone="+923001234567")
# print(user1)

# discount1 = Discount(discount=20)
# print(discount1)


class username(BaseModel):
    username:str
    @field_validator('username')
    def username(cls,values):
        if len(values) < 4:
            raise ValueError("Username must be at least 4 characters long")
        return values
    

class password(BaseModel):
    password:str
    conform_password:str
    @model_validator(mode="after")
    def password(cls,values):
        if values.password != values.conform_password:
            raise ValueError("Password and conform password must be same")
        return values
    
user1=username(username="aziz")
print(user1)
pas=password(password="123456", conform_password="123456")
print(pas)