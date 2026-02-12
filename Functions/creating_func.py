# def print_order(name, chai_type):
#     print(f"Order received from {name} for {chai_type} chai.")

# while True:
#     name = input("Enter your name:").lower()
#     if name == 'done':
#         break
#     chai_order = input("Enter the chai order (or type 'done' to exit):")
#     if chai_order == 'done':
#         break
#         print_order(name, chai_order)
        
        # complex function
'''def fetch_sales():
    print("Fetching the sale data") 
def valid_order() :
    print("Filtering the valid sales Data")   
def summarize_data():
    print("Summarizing the sales data")
def generate_report():
    fetch_sales()
    valid_order()
    summarize_data()
    print("Report is ready")

generate_report()'''


#                          Hiding the output of a function
# def get_input():
#     print(f"Getting the User input:")
# def validate_input():
#     print(f"Validating the User input:")
# def save_to_input():
#     print(f"Saving the User input:")

# def register_user():
#     get_input()
#     validate_input()
#     save_to_input()
#     print("Data is saved")
    
# register_user()   
   
   
   #          Readibility of code
"""def calculate_bills(cup,price_per_cup):
    return cup*price_per_cup

my_bills=calculate_bills(2,30)
print(f"Your bill is {my_bills}")
print("Order for table 2:",calculate_bills(3,40))"""


#           Tracebility of code
# def add_vat(price,vat_price):
#     return price*(100+vat_price)/100
# count=1
# orders=[100,150,200]
# for price in orders:
#     final_amount=add_vat(price,10)
#     print(f"Original price {count}:{price} ,Final amount with VAT {final_amount}")
#     count+=1




#     Scoope of a variable
'''def serve_chai():
    chai_type = "Masala" # local scope
    print(f"Inside function {chai_type}")


chai_type = "Lemon"
serve_chai()
print(f"Outside function: {chai_type}")'''


# def chai_counter():
#     chai_order = "lemon" # Enclosing scope
#     def print_order():
#         chai_order = "Ginger"
#         print("Inner:", chai_order)
#     print_order()
#     print("Outer: ", chai_order)

# chai_order = "Tulsi" # Global
# chai_counter()
# print("Global :", chai_order)



#                      Non local and Global variable
# chai_type = "ginger"
# def update_order():
#     chai_type = "Elaichi"
#     def kitchen():
#         nonlocal chai_type
#         chai_type = "Kesar"
#     kitchen()
#     print("After kitchen update", chai_type)
# update_order()

# chai_type = "Plain"

# def front_desk():
#     def kitchen():
#         global chai_type
#         chai_type = "Irnai"
#     kitchen()


# front_desk()
# print("Final global chai: ", chai_type)



#               Parameter passing
# chai="Ginger"
# def prepare_chai(order):
#     print("Preparing", order, "chai")
# prepare_chai(chai)
# print(chai)

#updation
'''chai_order=[1,2,3]
def edit_chai(order):
    order[1]=27
edit_chai(chai_order)
print(chai_order)'''


# ways of passing arguments
# 1 positional argument
# def make_chai(tea,milk,sugar):
#     print("Making tea with", tea, milk, sugar)
# make_chai("Ginger","Yes","low")
# make_chai(tea="lemon",milk="No",sugar="Medium")

# #combining positional and keyword arguments
# def special_tea(*ingredients,**extras):
#     print("Ingredient:",ingredients,"extras:",extras)
#     print("Extras:",extras)

# special_tea("Lemon","cardamom",sweetner="Honey",form="Yes")



#                  Return function
# def make_chai():
#     # return "Here is your masal chai"
#     print("Here is your masala chai")

# return_value = make_chai()

# print(return_value)

# def idle_chaiwala():
#     pass

# print(idle_chaiwala())

# def sold_cups():
#     return 120

# total = sold_cups()
# print(total)

# def chai_status(cups_left):
#     if cups_left == 0:
#         return "Sorry, chai over"
#     return "Chai is ready"
#     print("chai")

# print(chai_status(0))
# print(chai_status(5))


# def chai_report():
#     return 100, 20, 10 # sold, remaining

# sold, remaining, not_paid = chai_report()
# print("Sold: ", sold)
# print("Remaining: ", remaining)


# Different Types of function
'''def pure_chai(cups):
    return cups * 10

total_chai = 0

# not recommended
def impure_chai(cups):
    global total_chai
    total_chai += cups


def pour_chai(n):
    print(n)
    if n == 0:
        return "All cups poured"
    return pour_chai(n-1)

print(pour_chai(3))'''



# chai_types = ["light", "kadak", "ginger", "kadak"]


# strong_chai = list(filter(lambda chai: chai!="kadak", chai_types))

# print(strong_chai)


# def chai_flavor(flavor="masala"):

#     """Return the flavor of chai."""
#     # chai="ginger"
#     return flavor
# print(chai_flavor.__doc__)
# print(chai_flavor.__name__)

# help(len)

# def generate_bill(chai=0, samosa=0):
#     """
#     Calculate the total bill for chai and samosa

#     :param chai: Number of chai cups (10 rupees each)
#     :param samosa: NUmber of samosa (15 rupees each)
#     : return: (total amount, thank you message as string)
#     """
#     total = chai*10 + samosa*15
#     return total, "Thank you for visiting chaicode.com"



