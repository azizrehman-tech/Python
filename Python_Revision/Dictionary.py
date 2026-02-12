# #Dictionary:
# ''' is mutable
# key:value pairs
# Must be unique and immutable (strings, numbers, tuples)'''
# #Question 1
# info={
#     "name":"Aziz",
#     "age":23,
#     "City":"Peshawar",
#     "Country":"Pakistan"
# }
# print(info)
# print(info['name'])
# print(info.get("age","not found"))
# print(info.keys())

# #Question 2
# student = {
#     "name": "Ali",
#     "age": 20,
#     "grade": "B"
# }
# print(student)
# student['grade']="A"
# student['major']="Computer Science"
# student['gpa']=3.8
# print(student)

# #Question 3
# phone_book = {
#     "Ali": "123-4567",
#     "Sara": "234-5678",
#     "Ahmed": "345-6789",
#     "Fatima": "456-7890"
# }
# print(phone_book.keys())
# print(phone_book.values())
# print(phone_book.items())
# print(list(phone_book.keys()))
# print(list(phone_book.values()))

# #Question 4
# scores = {
#     "Ali": 85,
#     "Sara": 92,
#     "Ahmed": 78
# }
# print(scores['Ali'])
# print(scores.get("Sara","Not Found"))
# print(scores.get("Zain",0))
# print(scores)

# #Question 5
# inventory = {
#     "apples": 50,
#     "bananas": 30,
#     "oranges": 40,
#     "grapes": 25,
#     "mangoes": 15
# }
# remove=inventory.pop("oranges")
# print(remove)
# del inventory['grapes']
# print(inventory)
# print(len(inventory))

# #Question 6
# prices = {
#     "laptop": 1000,
#     "mouse": 25,
#     "keyboard": 75
# }
# prices['laptop']=900
# prices.update({"monitor": 300, "webcam": 80, "headphones": 60}
# )
# print(prices)
# print(len(prices))

# #Question 7
# students = {
#     "student1": {"name": "Ali", "age": 20, "grade": "A"},
#     "student2": {"name": "Sara", "age": 19, "grade": "B"},
#     "student3": {"name": "Ahmed", "age": 21, "grade": "A"}
# }
# print(students['student1']['age'])
# print(students['student3']['grade'])
# students['student2']["gpa"]=3.8
# print(students)

# #Question 8
# names = ["Ali", "Sara", "Ahmed", "Fatima"]
# scores = [85, 92, 78, 95]
# student_dict = dict(zip(names, scores))
# print(student_dict)
# print(student_dict['Sara'])
# # Question 9
# dict1 = {"a": 1, "b": 2, "c": 3}
# dict2 = {"d": 4, "e": 5, "f": 6}
# dict1.update(dict2)
# print(dict1)
# merge={**dict1,**dict2}
# print(merge)
# merge1=dict1 | dict2
# print(merge1)

# #Question 10
# user = {
#     "username": "aziz123",
#     "email": "aziz@email.com",
#     "age": 20
# }
# print("username" in user)
# print("password" in user)
# print("email" not in user)

# #Question 11
# product = {
#     "name": "Laptop",
#     "price": 1000,
#     "brand": "Dell",
#     "quantity": 5
# }
# print(list(product.keys()))
# print(list(product.values()))
# print(1000 in product.values())
# print(len(product))
# copy_product=product.copy()
# copy_product['price']=900
# print(product)
# print(copy_product)

# #Question 12
# sentence = "python is great python is fun python is powerful"
# words = sentence.split()
# empty_dict={}
# for word in words:
#     if word in empty_dict:
#         empty_dict[word] += 1
#     else:
#         empty_dict[word] = 1
# print(empty_dict)

# #Question 13
# gradebook = {
#     "Ali": [85, 90, 78, 92],
#     "Sara": [92, 88, 95, 90],
#     "Ahmed": [78, 82, 75, 80]
# }
# print(gradebook['Ali'])
# print(gradebook['Sara'][0])
# print("Ali average: ",sum(gradebook['Ali']) / len(gradebook['Ali']))
# gradebook['Ahmed'].append(88)
# print(gradebook)

# #Question 14
# inventory = {
#     "laptop": {"price": 1000, "stock": 5, "category": "electronics"},
#     "mouse": {"price": 25, "stock": 50, "category": "accessories"},
#     "keyboard": {"price": 75, "stock": 30, "category": "accessories"}
# }
# print(inventory['laptop']['price'])
# print(inventory['mouse']['stock'])
# inventory['keyboard']['stock'] +=10
# inventory.update({"Moniter":{"price": 300, "stock": 15, "category": "electronics"}})
# total_laptop=inventory['laptop']['stock'] * inventory['laptop']['price']
# print("Total value of laptops in stock: ", total_laptop)
# print(inventory)

# #Question 15
# contacts = {
#     "Ali": {"phone": "123-4567", "email": "ali@email.com", "city": "Dubai"},
#     "Sara": {"phone": "234-5678", "email": "sara@email.com", "city": "Abu Dhabi"},
#     "Ahmed": {"phone": "345-6789", "email": "ahmed@email.com", "city": "Dubai"}
# }
# print(contacts['Ali'])
# print(contacts['Sara']['email'])
# contacts['Ahmed']['city']="Sharjah"
# contacts.update({"Fatima":{"phone": "456-7890", "email":"fatima@email.com ","city": "Dubai"}})
# for i, phones  in contacts.items():
#      print(f"Phone: {phones['phone']}") 
# print(len(contacts))

# #Question 16
# temperatures_c = {
#     "Dubai": 35,
#     "London": 18,
#     "New York": 25,
#     "Tokyo": 22,
#     "Sydney": 20
# }

# temperatures_f = {
#     "Dubai": (temperatures_c["Dubai"] * 9/5) + 32,
#     "London": (temperatures_c["London"] * 9/5) + 32,
#     "New York": (temperatures_c["New York"] * 9/5) + 32,
#     "Tokyo": (temperatures_c["Tokyo"] * 9/5) + 32,
#     "Sydney": (temperatures_c["Sydney"] * 9/5) + 32
# }

# print("Temperatures in Celsius:", temperatures_c)
# print("Temperatures in Fahrenheit:", temperatures_f)

# print("\nDubai Temperature:")
# print("Celsius:", temperatures_c["Dubai"])
# print("Fahrenheit:", temperatures_f["Dubai"])

# a=3
# b=4
# a*=2
# b-=a
# print(a>b and b>0)
