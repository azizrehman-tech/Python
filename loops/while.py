temperature=40
while temperature<100:
    print(f"current temperature :{temperature}")
    temperature+=15
print("Tea is ready to boil")

#Question 3
"""Imagine you’re building a backend feature for an ATM. Customers can request multiple withdrawals during one session. Your task is to simulate how the system should handle each request based on the account balance.
Tasks:
Use a while loop to iterate through the list named withdrawals.
For every withdrawal:
✅ If the current balance is enough:
Subtract the amount.
Append a success message: "Withdrawn: {amount}"
❌ If not enough:
Append a message: "Insufficient funds for requested amount: {amount}"
After all withdrawals:
Append the final balance as: "Remaining Balance: balance"
Return a list containing all the messages.
"""
#Program:
# def simulate_atm_withdrawals(balance: int, withdrawals: list[int]) -> list[str]:
#     # Write your code below this line
#     # Start with an empty list to hold messages
#     result = []
#     index = 0
#     while index < len(withdrawals):
#         amount = withdrawals[index]
#         if amount <= balance:
#             balance -= amount
#             result.append(f"Withdrawn: {amount}")
#         else:
#             result.append(f"Insufficient funds for requested amount: {amount}")
#         index += 1
#     result.append(f"Remaining Balance: {balance}")
#     return result
# pass

# break and continue
'''flavours=["ginger","out of stock","lemon","Discounted","tulsi"]
for flavour in flavours:
    if flavour=="out of stock":
        continue
    if flavour=="Discounted":
        # print(f"{flavour} item is found")
        break
    print(f"{flavour} item is found")
print(f"out of loop") 
pass   
staff=[("aziz", 25), ("hitesh", 30), ("aman", 28)]
for name,age in staff:
    if age>30:
        print(f"{name} eligible to manage the staff ")
        break
else:
    print(f"No staff member is eligible to manage the staff")  
 '''
 
 # Question 4
'''There is list named parcel_code which consist of barcods.
The system will go through each barcode in the list using a for loop:
If a barcode is "DAMAGED", skip it using continue and log: "Skipped damaged parcel".
If a barcode is "STOP", use break and log: "Critical error: Stopping scan".
For valid barcodes, log: "Scanned parcel: <barcode>".
If the loop completes without hitting a break, log: "All parcels scanned successfully" using for-else.
Return a list of all scan messages.'''
# def scan_parcels(parcel_codes: list[str]) -> list[str]:
#     log = []
#     for code in parcel_codes:
#         if code == "DAMAGED":
#             log.append("Skipped damaged parcel")
#             continue
#         if code == "STOP":
#             log.append("Critical error: Stopping scan")
#             break
#         log.append(f"Scanned parcel: {code}")
#     else:
#         log.append("All parcels scanned successfully")
#     return log

#walnus operator
# value=13
# remember=value%5
# if remember:
#     print(f"Not divisible,remember is {remember}")

# if remember:=value%5:
#     print(f"remember is  {remember}")

available_sizes = ["small", "medium", "large"]
if(requested_size:=input("enter your size:")) in available_sizes:
    print(f"serve the {requested_size} chai")
else:
    print("size not available")

# flavours=["ginger","mint","lemon","cloves"]
# print(f"Available flavour {flavours}")
# while (flavour:=input("choose your flavour:")) not in flavours:
#     print(f"Sorry,flavour {flavour} is not available")
# print(f"You choose {flavour} chai")    
# #WOrk with adictionary
# users = [
#     {"id": 1, "total": 100, "coupon": "P20"},
#     {"id": 2, "total": 150, "coupon": "F10"},
#     {"id": 3, "total": 80, "coupon": "P50"},
# ]

# discounts = {
#     "P20": (0.2, 0),
#     "F10": (0.5, 0),
#     "P50": (0, 10),
# }

# for user in users:
#     percent, fixed = discounts.get(user["coupon"], (0, 0))
#     discount = user["total"] * percent + fixed
#     print(f"{user["id"]} paid {user["total"]} and got discount for next visit of rupees {discount}")

