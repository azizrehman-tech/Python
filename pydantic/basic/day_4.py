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
from pydantic import BaseModel
from typing import List,Optional

class Comment(BaseModel):
    id: int
    content: str
    replies:Optional[List['Comment']]=None

Comment.model_rebuild()

comment=Comment(id=1, content="This is a comment", replies=[
    Comment(id=2,content="This is a reply to the comment",replies=[
        Comment(id=3, content="This is a reply to the reply")
        
        ]
    )
    ] 
)

print(comment)

   