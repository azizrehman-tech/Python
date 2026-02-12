# from functools import wraps
# def my_function(func):
#     @wraps(func)
#     def wrapper():
#         print("Something is happening before the function is called.")
#         func()
#         print("Something is happening after the function is called.")
#     return wrapper
# @my_function
# def greet():
#     print("Hi I am a decorator!")
    
# greet()
# print(greet.__name__)


# from functools import wraps

# def aziz(func):
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         print(f"Calling {func.__name__}")
#         result = func(*args, **kwargs)
#         print(f"Finished {func.__name__}")
#         return result
#     return wrapper

# @aziz
# def greet(type="green", milk="no"):  # Now both args have default values
#     print(f"Brewing {type} chai and milk status {milk}")

# greet()
# greet("lemon chai")


# from functools import wraps

# def log_activity(func):
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         print(f"🚀 Calling: {func.__name__}")
#         result = func(*args, **kwargs)
#         print(f"✅ Finished: {func.__name__}")
#         return result
#     return wrapper
# import time

# def log_activity(func):
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         print(f"🚀 Calling: {func.__name__}")
#         start = time.time()
#         result = func(*args, **kwargs)
#         end = time.time()
#         print(f"✅ Finished: {func.__name__} in {end - start:.4f} seconds")
#         return result
#     return wrapper


# @log_activity
# def brew_chai(type, milk="no"):
#     print(f"Brewing {type} chai and milk status {milk}")

# brew_chai("Masala")

from functools import wraps
# def authentication(func):
#     @wraps(func)
#     def wrapper(user_role):
#         if user_role != "admin":
#             print("Access denied, Admin only")
#             return None
#         else:
#             return func(user_role)
#     return wrapper
# @authentication
# def access_control(role):
#     print(f"Welcome {role} to the system")
# access_control("user")
# access_control("admin")
# from functools import wraps
# def only_admin_acess(func):
#     @wraps(func)
#     def wrapper(user_role):
#         if user_role != "admin":
#             print("Access denied, Admin only")
#             return None
#         else:
#             return func(user_role)
#     return wrapper
# @only_admin_acess
# def delete_all_data(role):
#     print("🔥 All data deleted!")
# delete_all_data("user")
# delete_all_data("admin")
# import time
# from functools import wraps
# def logging_time(func):
#     @wraps(func)
#     def wrapper(*args,**kwargs):
#         print(f"calling:{func.__name__}")
#         start = time.time()
#         result = func(*args,**kwargs)
#         end = time.time()
#         print(f"Finished: {func.__name__} ")
#         print(f"Time taken: {end - start:.6f} seconds")
#         return result
#     return wrapper
# @logging_time
# def add(a, b):
#     return a + b
# print("result:",add(5,7))

# import time
# from functools import wraps
# def only_admin_acess(func):
#     @wraps(func)
#     def wrapper(user_role): 
#        start=time.time()
#        if user_role != "admin": 
#           print("Access denied, Admin only")
#           return None
#        else:
#            func(user_role)
#        end=time.time()
#        print(f"Time taken: {end - start:.6f} seconds")
#     return wrapper
# @only_admin_acess
# def delete_all_data(role):
#     print("🔥 All data deleted!")
# delete_all_data("user")
# delete_all_data("admin")
    
# from functools import wraps

# def limit_calls(max_calls):
#     def decorator(func):
#         count = 0  # counter to track how many times function is called

#         @wraps(func)
#         def wrapper(*args, **kwargs):
#             nonlocal count  # to update outer variable
#             if count >= max_calls:
#                 print(f"🚫 Limit reached for {func.__name__}")
#                 return None
#             count += 1
#             return func(*args, **kwargs)
        
#         return wrapper
#     return decorator
# @limit_calls(3)
# def greet(name):
#     print(f"Hello, {name}!")

# greet("Aziz")
# greet("Aziz")
# greet("Aziz")
# greet("Aziz")


# from functools import wraps

# def log_io(func):
#     @wraps(func)
#     def wrapper(*args, **kwargs):
#         print(f"📥 Calling: {func.__name__} with args={args} kwargs={kwargs}")
#         result = func(*args, **kwargs)
#         print(f"📤 Output: {result}")
#         return result
#     return wrapper

# @log_io
# def multiply(x, y):
#     return x * y

# # Test the decorated function
# multiply(4, 5)
# multiply(x=2, y=3)


        