from pydantic import BaseModel,Field,computed_field,field_validator,model_validator

# class product(BaseModel):
#     price:float
#     quantity:int
#     @computed_field
#     @property
#     def total_price(self) -> float:
#         return self.price * self.quantity
    
# class Booking(BaseModel):
#     user_id:int
#     room_id:int
#     nights:int=Field(gt=1, description="Number of nights must be greater than 1")
#     rate_per_night:float
#     @computed_field
#     @property
#     def total_cost(self)->float:
#         return self.nights * self.rate_per_night
    
# booking1=Booking(user_id=1, room_id=101, nights=3, rate_per_night=150.0)
# print(booking1.total_cost)

class Person(BaseModel):
    first_name:str
    last_name:str
    @field_validator('first_name','last_name')
    def name_must_be_alpha(cls, value):
        if not value.istitle():
            raise ValueError("Name must contain only alphabetic characters and start with a capital letter")
        return value
    
person1=Person(first_name="Aziz", last_name="Rehman")
print(person1)

class User(BaseModel):
    email:str
    @field_validator('email')
    def normalize_email(cls, value):
        return value.lower()
    
class Product(BaseModel):
    price:str
    @field_validator('price')
    def parse_price(cls, value):
        if isinstance(value,str):
            return float(value.replace("$",""))
        
product1=Product(price="$19.99")
print(product1.price)

class DateRange(BaseModel):
    start_date:str
    end_date:str
    @model_validator(mode="after")
    def check_date_range(cls, values):
        if values.start_date >= values.end_date:
            raise ValueError("Start date must be before end date")
        return values
date_range1=DateRange(start_date="2024-01-01", end_date="2024-12-31")
print(date_range1)
