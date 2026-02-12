# user=int(input("Enter your Score:"))
# if 90 <= user <= 100:
#     grade = 'A'
# elif 80 <= user < 90:
#     grade = 'B'
# elif 70 <= user < 80:
#     grade = 'C'
# elif 60 <= user < 70:
#     grade = 'D'
# else:
#     grade = 'F'
# print(f"Your grade is: {grade}")

# #Question 2
# user=int(input("Enter a number:"))
# if user % 2 == 0 and user>0:
#     print(f"{user} is Even number and Positive")
# else:
#     print(f"{user} is Odd number and Negative")

# # #Question 3
# password="python123"
# user=input("Enter your password:")
# if user==password:
#     print("Access Granted")
#     print(len(password))
# else:
#     print("Access Denied")
 
 # #Question 4
# price=float(input("Enter the price of the item:"))
# if price>1000:
#     discount=price*0.20
#     final_price=price-discount
#     print(f"The final price after discount is: {final_price}")
# elif price>500:
#     discount=price*0.10
#     final_price=price-discount
#     print(f"The final price after discount is: {final_price}")
# else:
#      print(f"The final price is: {price}") 
#      print("No discount applied")
        
#Question 5
# print("1.Addition.")
# print("2.Subtraction.")
# print("3.Multiplication.")
# print("4.Division.")
# print("5.Modulus")
# user=int(input("Enter a choice:"))
# match user:
#     case 1:
#        n1=int(input("Enter the number:"))
#        n2=int(input("Enter the number:"))
#        add=n1+n2
#        print(f"The addition is: {add}")
#     case 2:
#         n1=int(input("Enter the number:"))
#         n2=int(input("Enter the number:"))
#         sub=n1-n2
#         print(f"The subtraction is: {sub}")
#     case 3:
#         n1=int(input("Enter the number:"))
#         n2=int(input("Enter the number:"))
#         mul=n1*n2
#         print(f"The multiplication is: {mul}")
#     case 4:
#         n1=int(input("Enter the number:"))
#         n2=int(input("Enter the number:"))
#         if n2==0:
#             print("Division by zero is not allowed")
#         else:
#             div=n1/n2
#             print(f"The division is: {div}")
#     case 5:
#         n1=int(input("Enter the number:"))
#         n2=int(input("Enter the number:"))
#         mod=n1%n2
#         print(f"The modulus is: {mod}")
#     case _:
#         print("Invalid option")

# #Question 6
# students = {
#     "Ali": {"age": 20, "grade": "A", "city": "Dubai"},
#     "Sara": {"age": 19, "grade": "B", "city": "Abu Dhabi"},
#     "Ahmed": {"age": 21, "grade": "A", "city": "Sharjah"}
# }
# user=input("Enter the student name:")
# if user in students:
#     info=students[user]
#     print(f"Age: {info['age']}, Grade: {info['grade']}, City: {info['city']}")
# else:
#     print("Student not found")

#Question 7
# numbers = [10, 20, 30, 40, 50]
# print("1. Add a number.")
# print("2. Remove a number.")
# print("3. Find maximum.")
# print("4. Find minimum.")
# print("5. Find sum.")
# choice=int(input("Enter your choice:"))
# match choice:
#     case 1:
#         n1=int(input("Enter the number:"))
#         numbers.append(n1)
#         print(f"number {n1} is added")
#         print(f"new list is :{numbers}")
#     case 2:
#         n1=int(input("Enter the number:"))
#         numbers.remove(n1)
#         print(f"number {n1} is remove")
#         print(f"new list is :{numbers}")
#     case 3:
#         print("Maximum number is:",max(numbers))
#     case 4:
#         print("Maximum number is:",min(numbers))
#     case 5:
#         print("sum of list",sum(numbers))
#     case _:
#         print("Invalid option:")

#Question 8
# python_students = {"Ali", "Sara", "Ahmed", "Fatima"}
# java_students = {"Sara", "Zain", "Omar", "Ahmed"}
# web_students = {"Ali", "Layla", "Zain", "Fatima"}
# user=input("Enter the name:")
# if user in python_students and user in java_students and user in web_students:
#     print(f"{user} is enrolled in all three courses.")
# elif user in python_students and user in java_students:
#     print(f"{user} is enrolled in Python and Java courses.")
# elif user in python_students and user in web_students:
#     print(f"{user} is enrolled in Python and Web Development courses.")
# elif user in java_students and user in web_students:
#     print(f"{user} is enrolled in Java and Web Development courses.")
# elif user in python_students:
#     print(f"{user} is enrolled in Python course.")
# elif user in java_students:
#     print(f"{user} is enrolled in Java course.")
# elif user in web_students:
#     print(f"{user} is enrolled in Web Development course.")
# else:
#     print(f"{user} is not enrolled in any course.")

#Question 9
# user1=input("convert from (C/F):").lower()
# temp=float(input("Enter the temperature:"))
# if user1=='c':
#     fahrenheit=(temp*9/5)+32
#     print(f"The temperature in Fahrenheit is: {fahrenheit:.2f} F")
# elif user1=='f':
#     celsius=(temp-32)*5/9
#     print(f"The temperature in Celsius is: {celsius:.2f} C")
    
#Question 10
# inventory = {
#     "laptop": {"price": 1000, "stock": 5},
#     "mouse": {"price": 25, "stock": 50},
#     "keyboard": {"price": 75, "stock": 0},
#     "monitor": {"price": 300, "stock": 10}
# }
# user=input("Enter the item name:")
# if user in inventory:
#     item=inventory[user]
#     if item['stock']>0:
#         print(f"The price of {user} is: ${item['price']}, Stock available: {item['stock']}")
#     else:
#         print(f"Sorry, {user} is out of stock.")
# else:
#     print("Item not found in inventory.")

# #Question 11
# weight=float(input("Enter your weight in kg:"))
# height=float(input("Enter your height in meters:"))
# bmi=weight/(height**2)
# if bmi<18.5:
#     category="Underweight"
# elif 18.5<=bmi<24.9:
#     category="Normal weight"
# elif 25<=bmi<29.9:
#     category="Overweight"
# else:
#     category="Obesity"
# print(f"Your BMI is: {bmi:.2f}, Category: {category}")
    
#Question 12

# computer_choice = "scissors"  

# user_choice = input("Enter rock, paper, or scissors: ").lower()

# print(f"You chose: {user_choice}")
# print(f"Computer chose: {computer_choice}")

# if user_choice == computer_choice:
#     print("It's a tie!")

# elif user_choice == "rock":
#     if computer_choice == "scissors":
#         print("You win! Rock beats Scissors")
#     else:
#         print("You lose! Paper beats Rock")

# elif user_choice == "paper":
#     if computer_choice == "rock":
#         print("You win! Paper beats Rock")
#     else:
#         print("You lose! Scissors beats Paper")

# elif user_choice == "scissors":
#     if computer_choice == "paper":
#         print("You win! Scissors beats Paper")
#     else:
#         print("You lose! Rock beats Scissors")

# else:
#     print("Invalid choice! Please choose rock, paper, or scissors.")

#Question 13

# contacts = {
#     "Ali": {"phone": "123-4567", "email": "ali@email.com"},
#     "Sara": {"phone": "234-5678", "email": "sara@email.com"},
#     "Ahmed": {"phone": "345-6789", "email": "ahmed@email.com"}
# }
# user=input("Enter the contact name:")
# if user in contacts:
#     info=contacts[user]
#     user1=input("What information do you want? (phone/email):").lower()
#     if user1=='phone':
#         print(f"Phone: {info['phone']}")
#     elif user1=='email':
#         print(f"Email: {info['email']}")
#     else:
#         print("Invalid option")
# else:
#     print("Contact not found")

#Question 14
# score = 0
# print("Question 1: What is the capital of France?")
# print("a) London  b) Paris  c) Berlin  d) Madrid")
# q1 = input("Enter your answer (a/b/c/d): ").lower()
# if q1 == "b":
#     score += 1
#     print("Correct!")
# else:
#     print("Wrong answer.")

# print("\nQuestion 2: What is 5 + 7?")
# print("a) 10  b) 11  c) 12  d) 13")
# q2 = input("Enter your answer (a/b/c/d): ").lower()
# if q2 == "c":
#     score += 1
#     print("Correct!")
# else:
#     print("Wrong answer.")

# print("\nQuestion 3: Which is a Python data type?")
# print("a) array  b) list  c) vector  d) matrix")
# q3 = input("Enter your answer (a/b/c/d): ").lower()
# if q3 == "b":
#     score += 1
#     print("Correct!")
# else:
#     print("Wrong answer.")

# print(f"\nYour total score is: {score}/3")

# if score == 3:
#     print("Excellent!")
# elif score == 2:
#     print("Good!")
# elif score == 1:
#     print("Need improvement")
# else:
#     print("Study more")





