from pydantic import BaseModel,ConfigDict
from typing import List
from datetime import datetime

class Address(BaseModel):
    street:str
    city:str
    postal_code:str

class User(BaseModel):
    id:int
    name:str
    email:str
    is_active:bool=True
    created_at:datetime
    address:Address
    tags:List[str]=[]   
    model_config=ConfigDict(
        json_encoders={
            datetime: lambda v: v.strftime("%Y-%m-%d %H:%M:%S")}
    )

user=User(
    id=1,
    name="John Doe",
    email="john.doe@example.com",
    created_at=datetime.now(),
    address=Address(street="123 Main St", city="Anytown", postal_code="12345"),
    is_active=False,
    tags=["admin", "user"]

)

python_dict=user.model_dump()
json_dict=user.model_dump_json()
print(json_dict)        

