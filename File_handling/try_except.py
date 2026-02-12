# chai_menu={"masala chai":30,"ginger":50}
# try:
#     print(chai_menu[2])
# except KeyError:
#     print("The Key we are trying to excess does not exit...")

# print("Hello World..")

# def chai(flovour):
#     try:
#         print(f"Preparing {flovour} chai...")
#         if flovour=="unknown":
#             raise ValueError("We do not have that flovour...")
#     except ValueError as e:
#         print("Error: ",e)
#     else:
#         print(f"{flovour} chai is served...")
#     finally:
#         print("Next customer please...")

# chai("Ginger")
# chai("unknown")

# def process_order(item,quantity):
#     try:
#         price={"masala":20}[item]
#         cost=price*quantity
#         print(f"Total cost is {cost}")
#     except KeyError:
#         print("Sorry this is not in our menu...")
#     except TypeError:
#         print("Enter the number...")

# process_order("ginger", 2)
# process_order("masala", "two")

# def process_order(item, quantity):
#     try:
#         menu = {"masala": 20, "ginger": 25, "elaichi": 30}

#         price = menu[item]            # KeyError if item not found
#         cost = price * int(quantity)       # TypeError if quantity is not a number

#     except KeyError:
#         print("Sorry, this item is not in our menu...")

#     except ValueError:
#         print("Please enter a correct numeric quantity...")

#     else:
#         print(f"Your order is successful! Total cost = {cost}")

#     finally:
#         print("Thank you! Visit again.\n")

# process_order("ginger", 2)
# process_order("masala", "two")
# process_order("karak", 1)


# def brew_chai(flavor):
#     if flavor not in ["masala", "ginger", "elaichai"]:
#         raise ValueError("Unsupported chai flavor...")
#     print(f"brewing {flavor} chai...")

# brew_chai("masala")
# brew_chai("mint")

# class OutOfMind(Exception):
#     pass

# def ginger(milk,sugar):
#     if milk==0 or sugar==0:
#         raise OutOfMind("Missing milk or sugar")
#     print("Chai is ready...")

# ginger(0, 1)

# class OutOfMind(Exception):pass

# def HaseebChai(item,qty):
#     try:
#         menu={"masala":30,"ginger":40,"lemon":50}
#         if item not in menu:
#             raise OutOfMind("That chai is not available...")
#         if  not isinstance(qty,int):
#             raise TypeError("Cups must be in number...")
#         total=menu[item]*qty
#         print(f"Your bill for {qty} cups of {item} chai: rupees {total}")
#     except Exception as e:
#         print("Error:",e)


# HaseebChai("hhhhh",8)
# HaseebChai("lemon","two")
# HaseebChai("ginger",3)

file=open("data.txt","w")
try:
    file.write("Aziz zan change kawee or bas koshish kawee")
finally:
    file.close()

with open("AI.txt","w") as file:
    file.write("Future AI Engineer and for money....")

# file=open("AI.txt","r")
# for line in file:
#     print(line)
# file.close()

# with open("data.txt", "r") as file:
#     for line in file:
#         print(line)
# with open("AI.txt","a") as file:
#     file.write("\nTry to Word Hard....")

# import os
# if os.path.exists("data.txt"):
#     print("File found....")
# else:
#     print("Not found...")
# try:   
#     with open("data.txt","r") as file:
#         print(file.read())
# except FileNotFoundError:
#     print("file does not exist...")



# # num1=int(input("number:"))
# # num2=int(input("number:"))
# # try:
# #     if num2==0:
# #         raise ZeroDivisionError("number must positive")
# #     else:
# #         divide=num1/num2
# #         print("Division:",divide)
# # except Exception as e:
# #     print("Error:",e)

# name=input("enter file name:")
# import os
# try:
#     if os.path.exists(name):
#         print("file Found")
#         with open("name","r")as file:
#             file.read()
# except FileNotFoundError:
#     print("File not found...")

# try:
#     note = input("Enter your note: ")
#     with open("notes.txt", "a") as f:
#         f.write(note + "\n")
#     print("Note saved successfully!")
# except Exception as e:
#     print("Error:", e)

# import json

# student = {
#     "name": "Yuri",
#     "age": 18,
#     "skills": ["Python"]
# }

# try:
#     with open("student.json", "w") as f:
#         json.dump(student, f, indent=4)
#     print("Student info saved in JSON file!")
# except Exception as e:
#     print("Error:", e)


# import json

# try:
#     with open("student.json", "r") as f:
#         data = json.load(f)
#         print("Skills:", data["skills"])
# except FileNotFoundError:
#     print("JSON file not found!")
# except Exception as e:
#     print("Error:", e)

