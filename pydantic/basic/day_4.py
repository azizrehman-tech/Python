# from pydantic import BaseModel,Field
# from typing import List,Optional

# class Address(BaseModel):
#     street:str
#     city:str
#     zip_code:str

# class User(BaseModel):
#     id:int
#     name:str
#     email:str
#     address:Address

# user_data={
#     "id":1,
#     "name":"John Doe",
#     "email":"azizrehman@gmail.com",
#     "address":{
#         "street":"123 Main St",
#         "city":"Anytown",
#         "zip_code":"12345"
#         }
# }

# user=User(**user_data)
# print(user)


# address=Address(street="123 Main St", city="Anytown", zip_code="12345")

# user=User(id=1, name="John Doe", email="azizrehman@gmail.com", address=address)
# print(user)
# from pydantic import BaseModel
# from typing import List,Optional

# class Comment(BaseModel):
#     id: int
#     content: str
#     replies:Optional[List['Comment']]=None

# Comment.model_rebuild()

# comment=Comment(id=1, content="This is a comment", replies=[
#     Comment(id=2,content="This is a reply to the comment",replies=[
#         Comment(id=3, content="This is a reply to the reply")
        
#         ]
#     )
#     ] 
# )

# print(comment)

from pydantic import BaseModel
from typing import List,Optional,Union

class Address(BaseModel):
    street:str
    city:str
    zip_code:str

class Company(BaseModel):
    name:str
    address:Address

class Employee(BaseModel):
    name:str
    company:Optional[Company]=None

class TextContent(BaseModel):
    type:str="text"
    content:str

class ImageContent(BaseModel):
    type:str="image"
    url:str
    alt_text:str

class Article(BaseModel):
    title:str
    sections:list[Union[TextContent,ImageContent]]

class Country(BaseModel):
    name:str
    code:str

class State(BaseModel):
    name:str
    country:Country

class City(BaseModel):
    name:str
    state:State

class Address(BaseModel):
    street:str
    city:City
    postal_code:str

class Organization(BaseModel):
    name:str
    address:Address
    branches:list[Address]=[]

organization=Organization(
    name="Global Corp",
    address=Address(street="123 Main St", city=City(name="Anytown", state=State(name="AnyState", country=Country(name="USA", code="US"))), postal_code="12345")
)
print(organization)
# company=Company(name="Tech Co", address=organization.address)
# employee=Employee(name="Alice", company=company)
# print(employee)

   