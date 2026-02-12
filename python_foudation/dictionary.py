student={
    "name":"Hitesh",
    "age":24,
    "courses":"Python Programming"
}

# print(student['name'])
# print(student)
# student["age"]=35
# student["grade"]='A'
# student['major']="Computer Science"
# student['gpa']=3.8
# print(student)
# del student['grade']
# grades=student.get("grade","Not found")
# print(grades)

# contact={
#     "Shahab":"123-4444",
#     "Aziz":"321-345666",
#     "Sohail":"446-5433",
#     "Ahmad":"333-234323"
# }
# print(contact.values())
# print(contact.keys())
# print(contact.items())
# print(list(contact.keys()))
# print(list(contact.values()))

#Question 5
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

# prices={
#     "laptop":1000,
#     "mouse":25,
#     "keyboard":45
# }
# prices['laptop']=900
# print(prices)
# prices.update({"monitor":200,"wedm":20,"speakers":50})
# print(prices)

#Question 7
# students = {
#     "student1": {"name": "Ali", "age": 20, "grade": "A"},
#     "student2": {"name": "Sara", "age": 19, "grade": "B"},
#     "student3": {"name": "Ahmed", "age": 21, "grade": "A"}
# }
# for student_id, info in students.items():
#     print(student_id, info)
#     print(f"{student_id}: Name: {info['name']}, Age: {info['age']}, Grade: {info['grade']}")

# print(students['student1']['name'])
# print(students["student2"]['grade'])
# students["student3"]['gpa']=3.9
# print(students)

# names = ["Ali", "Sara", "Ahmed", "Fatima"]
# scores = [85, 92, 78, 95]
# studen_dict=dict(zip(names,scores))
# print(studen_dict)

# Question 9
# dict1 = {"a": 1, "b": 2, "c": 3}
# dict2 = {"d": 4, "e": 5, "f": 6}
# dict1.update(dict2)
# print(dict1)
# merge={**dict1, **dict2}
# print(merge)
# merge1=dict1 | dict2
# print(merge1)

'''Set defualt values for missing keys in a dictionary'''
# student = {"name": "Amit"}
# email=student.setdefault("email", "no@email.com")
# print(email)
# print(student)
'''Key exists in dict but not change the value'''

# name=student.setdefault("name","Unknown")
# print(name)
# print(student)

# words = ["apple", "banana", "apricot", "blueberry", "avocado"]
# groups={}
# for word in words:
#     first_letter=word[0]
#     groups.setdefault(first_letter,[]).append(word)
# print(groups)

# student = {"name": "Amit", "age": 22, "grade": "A"}

# # Get all keys
# print(list(student.keys()))    # ['name', 'age', 'grade']

# # Get all values
# print(list(student.values()))  # ['Amit', 22, 'A']

# # Get all pairs
# print(list(student.items()))   # [('name', 'Amit'), ('age', 22), ('grade', 'A')]

# # Iterate properly
# for key, value in student.items():
#     print(f"{key}: {value}")

#update
# student={
#     "name":"Hitesh",
#     "age":24,
#     "courses":"Python Programming"
# }
# st2={
#     "name":"Hitesh Kumar",
#     "age":25,
#     "grade":"A",
#     "gpa":3.9
# }
# student.update(st2)
# print(student)
# for key,value in student.items():
#     print(f"{key}:{value}")
#     # also key argument can be used
# student.update({"Position ranked":26})

# pop and popitem
# student = {"name": "Amit", "age": 22, "grade": "A"}
# age=student.pop("age")
# print(age)

print("*"*50)
print("Welcome to the Aziz Restuarant")
print("*"*50)

orders={
    "Somosa",
    "Parahta",
    "Cheese paratha",
    "Aloo paratha",
    "Chicken paratha"
}
for i ,order in enumerate(orders,1):
    print(f"{i}: {order}")
ord_input=input("Enter your order number:")
if ord_input==orders:
    print(orders[ord_input])