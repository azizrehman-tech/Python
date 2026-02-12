# import random
# number=random.randint(1, 100)

# while True:
#     userChoice=input("Guess the target(1,100) or 'q' for quit: ").lower()
#     if userChoice=="q":
#         break
    
#     userChoice=int(userChoice)
#     if userChoice==number:
#         print("Success : Correct Guess!!")
        
#     elif userChoice<number:
#         print("Your number was too small.Take a bigger one...")
        
#     else:
#         print("Your number was too big.Take a smaller one...")
        
# print("------------GAME OVER--------------")


#------------------Password Generator-------------------
# import random
# import string

# pass_len=8
# char_values=string.ascii_letters+string.digits+string.punctuation
# password=""

# pass_w="".join([random.choice(char_values)   for i in range(pass_len)])
# print("Your password:",pass_w)
# for i in range(pass_len):
#     password+=random.choice(char_values)
    
# print("Your password is =",password)

# class Circle:
#     pi = 3.14  # class attribute
    
#     def __init__(self, radius):
#         self.radius = radius  # instance attribute
    
#     def area(self):
#         return self.pi * self.radius ** 2

# c1 = Circle(5)
# print(c1.area())  # 78.5
