# fruits_list=["apple","banana","mangoes"]
# fruit_tuple=("pineappple","peach","watermelon")
# if "apple" in fruits_list:
#     fruits_list[0]="grapes"
#     print(f"apple is replced with {fruits_list[0]}")
# else:
#     print("apple not found in fruits_list")
# if "apple" in fruit_tuple:
#     print("Apple in tuple, but can't modify:", fruit_tuple)
# else:
#     print("Apple not in tuple:", fruit_tuple) 

  
# scores = {"Alice": 85, "Bob": 75, "Charlie": 90}
# student = "Alice"

# if scores[student] > 80:
#     print(f"{student} passed with {scores[student]}!")
# else:
#     print(f"{student} failed with {scores[student]}.")

'''text="python"
char_set=set(text[0:3])
if "a" in char_set:
    print(f"Character 'a' is found in {char_set}")
else:
    print(f"Character 'a' is not found in {char_set}")'''
    
people=[("Aziz",23),("Ali",14),("Aisha",16)]  
people_dict=dict(people)
if people_dict["Aziz"] >18:
    print(f"Aziz is an adult with age {people_dict['Aziz']}")
else:
    print(f"Aziz is a minor with age {people_dict['Aziz']}")

 
"""set1={1,2,3,4}
set2={4,5,6}
if set1 & set2:
    print(f"Intersection not empty {set1 & set2}")
else:
    set1.add(4)
    print(f"intersection was empty,added 4 to set1 {set1}")"""
    
# Grocery Inventory Manager
# Initialize dictionary to store items: name -> (price, quantity)
# inventary={
#     "apple":(1.0,10),   #price:1.0,Quantity:10
#     "bread":(2.5,5),
#     "milk":(3.0,2)
# }
# # List to track low-stock items (quantity <= 5)
# low_stock=["milk"] #intiallly milk is low
# #tuple of items categories
# categories=("fruits","bakery","dairy")
# #set of unique items tags
# items_tsgs={"fresh","packaged"}
# #check if item is in inventory
# items="apple"
# if items in inventary:
#     price,quantity=inventary[items]
#     print(f"{items} is available at ${price} each,Quantity: {quantity}")
#     #check if item is low in stock
#     if quantity <=5:
#         if items not in low_stock:
#             low_stock.append(items)
#         print(f"Warning: {items} is low on stock!")
#     else:
#             print(f"{items} is in stock with sufficient quantity.")
# else:
#     print(f"{items} is not available in the inventory.")
# #apply discount on items
# category=categories[0]    
# if items in inventary and category=="fruits":
#     price, quantity = inventary[items]
#     discounted_price = price * 0.9  
#     inventary[items] = (discounted_price, quantity)
#     print(f"Discounted price for {items} is ${discounted_price:.2f}")
# else:
#     print(f"No discount applied for {items} in category {category}")
# # add new tag to items
# if items in inventary:
#     items_tsgs.add("organic")
#     print(f"Added 'organic'. New tags: {items_tsgs}")
# else:
#     print(f"Cannot add tag 'organic' for {items} as it is not in inventory.")
# # Check if a tag exists
# tag = "fresh"
# if tag in items_tsgs:
#     print(f"Tag '{tag}' found in item tags.")
# else:
#     print(f"Tag '{tag}' not found.")   


#monthly expenses tracker
"""budget={
    "food":(50.0, 100.0),   #amount spent, budget limit
    "transport":(30.0, 80.0),
    "entertainment":(20.0, 50.0)
} 
high_expenses = ["transport"]  # List to track categories with high expenses
#tuple of categories
categories=("food", "transport", "entertainment")
expense_tags={"essential","optional"}
print("Monthly Expenses Tracker")
print(f"Initial Budget: {budget}")
print(f"Expense Tags: {expense_tags}")
print(f"Categories: {categories}")
# Check if a category is in the budget
category="food"
if category in budget:
    amount_spend,budget_limit=budget[category]
    print(f"{category} is available at {amount_spend} budget limit {budget_limit}")
    if amount_spend > budget_limit*0.8:
        if category not in high_expenses:
            high_expenses.append(category)
            print(f"Warning: {category} has high expenses!")
    else:
        print(f"{category} is within budget.")
else:
    print(f"{category} is not available in the budget.")
category==categories[0]
if category in budget and category=="food":
    amount_spend,budget_limit=budget[category]
    discounted_amount=amount_spend * 0.9  # Apply a 10% discount
    budget[category]=(discounted_amount, budget_limit)
    print(f"Discounted amount for {category} is ${discounted_amount:.2f}")
else:
    print(f"No discount applied for {category} in category {category}")
if category in budget:
    expense_tags.add("tracker")   
    print(f"Added 'tracker'. New tags: {expense_tags}")
else:
    print(f"Cannot add tag 'tracker' for {category} as it is not in budget.")"""
                      
# fruits=["apple", "banana", "mango", "orange"]   
# print(f"second one {fruits[1]} : last one {fruits[3]} ")
# fruits[2]="grapes"
# print(f"fruits {fruits}")
# colors1 = ["red", "blue"] 
# colors2 = ["green", "yellow"]
# colors = colors1 + colors2
# print(colors)

# student = {
#     "name": "Areeba",
#     "age": 18,
#     "subjects": ("Math", "English", "Physics"),
#     "city": "Lahore"
# }
# print(f"Student Name: {student['name']}")
# print(f"subjects: {student['subjects'][1]}")
# if student["age"] >= 18:
#     print(f"Eligible for college:{student['name']}")
# else:
#     print(f"Too young :{student['name']}")
            
# movie_ratings = {
#     "Inception": 9,
#     "Titanic": 8,
#     "Barbie": 7
# }
# movie=input("Enter a movie name: ")
# if movie in movie_ratings:
#     print(f"Movie rating: {movie_ratings[movie]}")
# else:
#     print(f"{movie} not found in ratings.")
 
        
    
            