from datetime import datetime 
# def get_int(prompt):
#     while True:
#         try:
#             return int(input(prompt))
#         except ValueError:
#             print("❌ Please enter a valid number.")

# def get_float(prompt):
#     while True:
#         try:
#             return float(input(prompt))
#         except ValueError:
#             print("❌ Please enter a valid number.")
        
# num_people=get_int("How many people are there in the group? ")
# names=[]

# for i in range(num_people):
#     name=input(f"Enter the name of person #{i+1}: ").strip()
#     names.append(name)

# total_bills=get_float("Enter the bills amount in number: ")
# share=round(total_bills/num_people,2)

# print("\n"+"*"*50)
# print(f"Total bills:{total_bills}")
# print(f"Each person owes {share}")
# print("\n Each Person bills:\n")
# for i,name in enumerate(names,1):
#      print(f"{i}.{name} owes {share} rupees")
# print("\n"+"*"*50)

# save_data=input("Do you want to write data in text files(y/n): ").lower().strip()
# if save_data=="y":
#     timestamp = datetime.now().strftime("%d/%m/%Y, %H:%M:%S")
#     with open("Share.txt","w") as f:
#         f.write("********** BILL SHARING SUMMARY **********\n")
#         f.write(f"Saved on: {timestamp}\n") 
#         f.write(f"Total bills:{total_bills}\n")
#         f.write(f"Each person have:{share}\n")
#         f.write("------------------------------------------\n")
#         for i, name in enumerate(names,1):
#             f.write(f"{i}.{name} owes {share}\n")
#         f.write("------------------------------------------\n")
#     print("file save successfully.")

def num_input(prompt):
    try:
        return int(input(prompt))
    except ValueError:
        return f"Plz enter the valid number"

def harch_input(prompt):
    try:
        return float(input(prompt))
    except ValueError:
        return f"Plz enter the valid number"
    
num_people=num_input("How many people in the group:")
names=[]
for i in range(num_people):
    name=input(f"Enter the name of person #{i+1}.")
    names.append(name)

harcha=harch_input("Enter the bill amount in number:")
share=round(harcha/num_people,2)

print("\n"+"*"*50)
print(f"Total bills:{harcha}")
print(f"Each person owes {share}")
print("\n Each Person bills:\n")
for i,name in enumerate(names,1):
     print(f"{i}.{name} owes {share} rupees")
print("\n"+"*"*50)
save_data=input("Do you want to write data in text files(y/n): ").lower().strip()
if save_data=="y":
    timestamp = datetime.now().strftime("%d/%m/%Y, %H:%M:%S")
    with open("Share.txt","w") as f:
        f.write("********** BILL SHARING SUMMARY **********\n")
        f.write(f"Saved on: {timestamp}\n") 
        f.write(f"Total bills:{harcha}\n")
        f.write(f"Each person have:{share}\n")
        f.write("------------------------------------------\n")
        for i, name in enumerate(names,1):
            f.write(f"{i}.{name} owes {share}\n")
        f.write("------------------------------------------\n")
    print("file save successfully.")








    
        