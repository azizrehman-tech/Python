# def chai():
#     yield "Cup 1: Masala Chai"
#     yield "Cup 2: ginger tea"
#     yield "Cup 3: lemon tea"
# stall=chai()
# for i in stall:
#     print(i)
    
# def get_chai_list():
#     return ["Cup 1", "Cup 2", "Cup 3"]
# stall=get_chai_list()
# print(stall)


# Generator function
# def get_chai_gen():
#     yield "Cup 1"
#     yield "Cup 2"
#     yield "Cup 3"
# chai=get_chai_gen()
# print(next(chai))
# print(next(chai))
# print(next(chai))
# print(next(chai)) # gives you an error

#infinite generator function
'''def get_chai_gen():
    count=1
    while True:
        yield f"refill #{count}"
        count+=1
stall=get_chai_gen()
user2=get_chai_gen()
for __ in range(5):
    print(next(stall))
    
for __ in range(3):
    print(next(user2))'''


# Generator function sending value to the yield
# def sendiing_value_yield():
#     name = yield "Enter your name: "
#     print(f"Hello, {name}!")
#     while True:
#         yield "Do you want to continue? (yes/no): "
#         choice = yield
#         if choice.lower() == "yes":
#             continue
#         else:
#             break
# stall=sendiing_value_yield()   
# print(next(stall))
# print(next(stall))

# def value_sending():
#     print("Welcome!What chai would you like to order?")
#     order=yield
#     while True:
#         print(f"Your order is {order}")
#         order=yield
# stall=value_sending()
# next(stall)
# stall.send("masala chai")
# stall.send("black coffee")
# user_input=input("Aziz is love someone:")
# stall.send(user_input)
# def order_system():
#     print("Welcome to Chai StalL! Type 'done' to exit.")
#     order = yield
#     while True:
#         if order.lower() == "done":
#             print("Thank you for visiting! Goodbye 👋")
#             break
#         print(f"Your order is: {order}")
#         order = yield

# # --- Usage ---
# stall = order_system()
# next(stall)  
# stall.send("masala chai")
# stall.send("green tea")
# # stall.send("done")




# close generator
# def local_chai():
#     yield "masala chai"
#     yield "black coffee"
    
# def imported_chai():
#     yield "Quetta chai"
#     yield "Sahiwal tea"

# def full_menu():
#     yield from local_chai()
#     yield from imported_chai()
# for chai in full_menu():
#     print(chai)

# squares = (x

# x for x in range(1, 6))  # This is a generator, not a list
# print(squares)
    
# even_number=(number for number in range(1,11) if number%2==0)  
# for number in even_number:
#     print(number)  

# square=(number*number for number in range(1,11) if number%2!=0 )   
# for number in square:
#     print(number)
# words = ["python", "data", "ai", "science"]
# length=( len(word) for word in words )
# for lengths in length:
#     print(lengths)

# square=(number*number*number  for number in range(1,11))
# # for number in square:
# #     print(number)  
 
# # numbers = [10, 3, 4, 9, 12, 15, 20]
# # squares = ("even" if number%2==0 else "odd" for number in numbers)
# # for number in squares:
# #     print(number)

# sentence = "python is fun and powerful"
# words=(word.upper() for word in sentence.split() if len(word)>3 )
# for i in words:
#     print(i)
# def cube():
#     count=1
#     while True:
#         yield count**3
#         count+=1
# number=cube()
# for __ in range(5):
#     print(next(number))

# def even(n):
#     for i in range(1,n+1):
#         if i%2==0:
#             yield i
# for number in even(10):
#     print(number)

# def lenght(sentence):
#     for word in sentence.split():
#         if len(word) %2==0:
#          yield word
# sentences=input("Enter a sentence or word  automatically gives number of letters in each word: ")
# for length in lenght(sentences):
#     print(length) 

# def length(sentence):
#     for word in sentence.split():
#         if len(word) %2!=0:
#          yield word.upper()
# sentences=input("Enter a sentence or word  automatically gives number of letters in each word: ")
# for length in length(sentences):
#     print(length) 

# def number_square(number):
#     for i in number:
#         if i%3==0:
#             yield i**2
            
# numbers=[3, 5, 9, 12, 15, 22]
# for number in number_square(numbers):
#     print(number) 

# def length(sentence):
#     # (word  for word in sentence.split() if "a" in len(word))
#     yield from (word.lower().count("a")  for word in sentence.split() if "a" in word) 
# sentences="Amazing data science and analytics"
# for length in length(sentences):
#     print(length) 
   
   
# def discounted_prices(prices):
#     yield from(price*0.90  for price in prices if price>1000)
   
# prices = [2500, 999, 1200, 750, 3000, 450]
# for price in discounted_prices(prices):
#     print(price) 


# def dic_gen(students):
#     yield from(f"{name} passed with {score} marks." for name,score in students.items() if score>=50)
    
# students = {
#     "Ali": 85,
#     "Sara": 42,
#     "Hassan": 30,
#     "Zara": 92,
#     "Noman": 55
# }
# for student in dic_gen(students):
#     print(student)

# def available_products(products):
#     yield from(f"{name} is in stock with {quantity} units."for name,quantity in products.items() if quantity>0 )
     
# products = {
#     "laptop": 15,
#     "mouse": 0,
#     "keyboard": 10,
#     "monitor": 0,
#     "charger": 8,
#     "phone": 25
# }
# for product in available_products(products):
#     print(product)

# def high_rated_movies(reviews):
#     yield from(f"{movie["title"]} is a top rated movie with {movie["rating"]} star."for movie in reviews if movie['rating']>=8 )
# reviews = [
#     {"title": "Inception", "rating": 9.2},
#     {"title": "The Room", "rating": 3.7},
#     {"title": "Avengers", "rating": 8.4},
#     {"title": "Cats", "rating": 4.2},
#     {"title": "Interstellar", "rating": 9.0}
# ]
# for movie in  high_rated_movies(reviews):
#     print(movie)  

# def active_min(steps_data):
#     yield from(f"Active minute detected:{step} steps"for step in steps_data if step>=100)

# steps_data = [12, 90, 300, 5, 0, 210, 150, 2, 400]
# for steps in active_min(steps_data):
#     print(steps)
# def high_temp_alert(temperatures):
#     yield from(f"⚠️ High temperature alert: {temp}" for temp in temperatures if temp>38)
# temperatures = [32, 36, 37.5, 39, 41, 33, 38.5, 35]
# alerts=list(high_temp_alert(temperatures))
# for alert in alerts:
#     print(alert)  
# print(f"Total alerts:{len(alerts)}")

# Step 1
# sentence=input("Enter the sentence:")
# def word_length(sentence):
#     for word in sentence.split():
#         yield len(word)


# word_dic={word:len(word) for word in sentence.split()}
# print(" Word length dictionary:")
# print(word_dic)
# long_words=(word for word in sentence.split() if len(word)>4)
# for words in long_words:
#     print(words)


# def filter_expensive_orders(order_list):
#     for order in order_list:
#         if order['price']>1000:
#             yield order

# orders = [
#     {"item": "laptop", "price": 2500, "quantity": 1},
#     {"item": "mouse", "price": 500, "quantity": 2},
#     {"item": "monitor", "price": 1800, "quantity": 1},
#     {"item": "cable", "price": 150, "quantity": 3},
#     {"item": "keyboard", "price": 1200, "quantity": 1}
# ]
# dic_order={order['item']:order['quantity']  for order in orders}
# print("Item and quantity dictionary:")
# print(dic_order)
# word_length=(order["item"]  for order in orders if len(order["item"])>5)
# for word in word_length:
#     print(word)
# print("Expensive Order")
# for order in filter_expensive_orders(orders):
#     print(order)

# def on_sale_items(products):
#     for product in products:
#         if product['price'] < 1000:
#             yield product

# products = [
#     {"name": "phone", "price": 1500, "category": "electronics"},
#     {"name": "notebook", "price": 250, "category": "stationery"},
#     {"name": "headphones", "price": 800, "category": "electronics"},
#     {"name": "pen", "price": 50, "category": "stationery"},
#     {"name": "smartwatch", "price": 3000, "category": "electronics"}
# ]
# dic_product={product['name']:"Cheap" if product['price']<500 else "mid" if product['price']<2000 else"expensive" for product in products}
# print("Product and price dictionary:")
# print(dic_product)
# print("names of product length more than 6")
# length=(product["name"] for product in products if len(product['name'])>6)
# for word in length:
#     print(word)
# print("Prices less than 1000")
# for product in on_sale_items(products):
#     print(product)


# def high_value_stocks(stocks):
#     for stock in stocks:
#         if stock['price'] > 1000:
#             yield stock
 
# stocks = [
#     {"name": "Apple", "price": 1450},
#     {"name": "Tesla", "price": 900},
#     {"name": "Microsoft", "price": 2100},
#     {"name": "Meta", "price": 750},
#     {"name": "Amazon", "price": 3200},
#     {"name": "Zoom", "price": 400}
# ]
# stock_dic={stock['name']:"Low" if stock['price']<800 else "midium" if stock['price']<2000 else"high" for stock in stocks}
# print("Stock and price dictionary:")
# print(stock_dic)
# print("Stocks with price more than 1000")
# for stock in high_value_stocks(stocks):
#     print(stock)
# length=(stock["name"]  for stock in stocks if len(stock['name'])>5)
# for word in length:
#     print(word)





# def top_rated_movies(movies):

 
#     for movie in movies:
#         if movie['rating'] > 8.5:
#             yield movie
# movies = [
#     {"title": "The Matrix", "rating": 9.0},
#     {"title": "Cats", "rating": 3.1},
#     {"title": "Inception", "rating": 8.8},
#     {"title": "Joker", "rating": 8.4},
#     {"title": "Birdemic", "rating": 1.9},
#     {"title": "Parasite", "rating": 8.6},
#     {"title": "Soul", "rating": 7.9}
# ]
# print("Top rated movies:")
# for movie in top_rated_movies(movies):
#     print(movie)
# dic={movie['title']:"short" if len(movie['title'])<=4 else "medium"if len(movie['title'])<=7 else "long" for movie in movies}
# print("Movie title length dictionary:")
# print(dic)
# print("Movies with title length more than 6:")
# length=(movie["title"]  for movie in movies if len(movie['title'])>6)
# for word in length:
#     print(word)
# keyword = input("Enter a keyword to search in titles: ").lower()
# count = sum(1 for movie in movies if keyword in movie['title'].lower())
# print(f"Number of movies containing '{keyword}': {count}")


# num=lambda x:x*x
# print(num(5))

# add=lambda x,y:x+y
# print(add(3,7))

# numbers = [1, 2, 3, 4]
# number=list(map(lambda x:x**2,numbers))
# print(number)
# aziz=list(filter(lambda x:x%2==0,numbers))
# print(aziz)

# import sys

# # Create both list and generator
# numbers_list = [i for i in range(10000)]
# numbers_gen = (i for i in range(10000))

# # Get sizes
# list_size = sys.getsizeof(numbers_list)
# gen_size = sys.getsizeof(numbers_gen)

# print("List size:", list_size, "bytes")
# print("Generator size:", gen_size, "bytes")

# # How many times bigger is the list?
# times_bigger = list_size / gen_size
# print("List is", times_bigger, "times bigger than generator")
