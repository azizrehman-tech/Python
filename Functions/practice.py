# You are building an Order Invoice Generator system for a restaurant. The function should be versatile enough to accept a customer's name, a flexible number of ordered items, and a set of dynamic extra charges (like tax, service charge, etc.).
# Your Tasks:
# unction: generate_invoice(customer_name: str, *items: str, **charges: float) -> str
# customer_name: optional; defaults to "Guest" if not provided.
# items: an arbitrary number of strings representing food items ordered.
# *charges: keyword arguments representing different charges like tax=50.0, service=20.0, delivery=15.0, etc.
# Invoice Structure:
# Header: Invoice for <customer_name>
# Items Section (only if items are provided):
# Line: Items:
# Each item on its own line with format: - <item_name>
# Charges Section (only if charges are provided):
# Line: Charges:
# Each charge on its own line with format: <Charge_name>: <amount>
# At the end, the display Total Amount Due: ₹<total>.
# Important Notes:
# Sum only the values from *charges for total.
# Items are only for listing, not costing.
# Charge names should be capitalized (e.g., tax becomes Tax)
# Use \n to join all lines into a single string
# Eamples:
# # Example 1: Full invoice with items and charges
# generate_invoice("Amit", "Burger", "Fries", tax=50.0, service=20.0)
# # Output:
# # Invoice for Amit:
# # Items:
# # - Burger  
# # - Fries
# # Charges:
# # Tax: 50.0
# # Service: 20.0
# # Total Amount Due: 70.0
 
# # Example 2: Only charges, no items
# generate_invoice("Riya", tax=30.0)
# # Output:
# # Invoice for Riya:
# # Charges:
# # Tax: 30.0
# # Total Amount Due: 30.0
# # Example 3: Default customer, no items or charges
# generate_invoice()
# # Output:
# # Invoice for Guest:
# # Total Amount Due: 0.0
# # Example 4: Only items, no charges
# generate_invoice("John", "Pizza", "Coke")
# # Output:
# # Invoice for John:
# # Items:
# # - Pizza
# # - Coke
# # Total Amount Due: 0.0
          #code
# def generate_invoice(customer_name: str = "Guest", *items: str, **charges: float) -> str:
#     # Write your code below this line
#     total = 0.0
#     invoice_lines = [f"Invoice for {customer_name}:"]
 
#     if items:
#         invoice_lines.append("Items:")
#         for item in items:
#             invoice_lines.append(f"- {item}")
 
#     if charges:
#         invoice_lines.append("Charges:")
#         for label, amount in charges.items():
#             invoice_lines.append(f"{label.capitalize()}: {amount}")
#             total += amount
 
#     invoice_lines.append(f"Total Amount Due: {total}")
#     return "\\n".join(invoice_lines)


# def greet_user(name):
#     print(f"Hello,{name}! Welcome to the python function.")
    
# name=input("Enter your name:")  
# greet_user(name)

# def multiply_by_two(number):
#     return number * 2

# number=int(input("Enter the number:"))
# print(f"The number is {multiply_by_two(number)}")


# def calculate_bills(price,quantity=1):
#     total=price*quantity
#     return total
# price=float(input("Enter the price:"))
# quantity=int(input("Enter the quantity:"))
# total_bill=calculate_bills(price,quantity)
# print(f"Your Total bill is {total_bill:.2f}")

# def check_eligibility(age):
#     if age >= 18:
#         return "Eligible to vote!"
#     else:
#         return "Not eligible to vote yet."
# age=int(input("Enter your age:"))
# age_checker=check_eligibility(age)
# print(age_checker)

# def filter_eligible_voters(ages):
#     total_voters=len(ages)
#     new_ages=[]
#     for age in ages:
#         if age >=18:
#             new_ages.append(age)
#     Eligible_voter=len(new_ages)
#     return total_voters,Eligible_voter,new_ages
# ages=[23,8,5,15,20,18,19]
# total,eligible,eligible_list=filter_eligible_voters(ages)
# print("total voters:",total)
# print("Eligible voters:",eligible)
# print("Eligible voters list:",eligible_list)

'''def generate_student_report(name, score):
    if score >= 90:
        grade = "A"
    elif score >= 75:
        grade = "B"
    elif score >= 60:
        grade = "C"
    elif score >= 40:
        grade = "D"
    else:
        grade = "F"
    return f"{name} has scored {score} and got grade {grade}."

students = [("Ali", 82), ("Sara", 93), ("Zain", 59), ("Nora", 35)]

for name, score in students:
    report = generate_student_report(name, score)
    print(report)'''

# def add(num1,num2):
#     return num1+num2
# def subtract(num1,num2):
#     return num1-num2
# def multiply(num1,num2):
#     return num1*num2
# def divide(num1,num2):
#     if num2!=0:
#      return num1/num2
#     else:
#         return "Error! Division by zero is not allowed."
# def remender(num1,num2):
#     return num1%num2
# print("simple calculator")
# print("1.Addition")
# print("2.Subtraction")
# print("3.Multiplication")
# print("4.Division")
# print("5.Remainder")
# print("6.Exit")
# while True:
#     choice=int(input("Enter your choice(1-6):"))
#     match choice:
#         case 1:
#             num1=int(input("Enter first number:"))
#             num2=int(input("Enter second number:"))
#             print(num1,"+",num2,"=",add(num1,num2))
#         case 2:
#             num1=int(input("Enter first number:"))
#             num2=int(input("Enter second number:"))
#             print(num1,"-",num2,"=",subtract(num1,num2))
#         case 3:
#             num1=int(input("Enter first number:"))
#             num2=int(input("Enter second number:"))
#             print(num1,"*",num2,"=",multiply(num1,num2))
#         case 4:
#             num1=int(input("Enter first number:"))
#             num2=int(input("Enter second number:"))
#             print(num1,"/",num2,"=",divide(num1,num2))
#         case 5:
#             num1=int(input("Enter first number:"))
#             num2=int(input("Enter second number:"))
#             print(num1,"%",num2,"=",remender(num1,num2))
#         case 6:
#             print("Exiting calculator.")
#             break
#         case _:
#             print("Invalid choice. Please choose a valid option.")


 
                        #Student Record system

# student_data=[]
# def add_student():
#     name = input("Enter student name: ").strip().lower()
#     age=int(input("Enter student age:"))
#     score=float(input("Enter the student score:"))
#     student={
#         "name":name,
#         "age":age,
#         "score":score
#     }
#     student_data.append(student)
#     print("Student added sucessfully")
# def show_all_students():
#     if not student_data:
#         print("No students in the list")
#     else:
#         for student in student_data:
#             print(f"Name:{student['name']} Age:{student['age']} Score:{student['score']}")
# def search_name():
#     name = input("Enter student name to search: ").strip().lower()
#     found=False
#     for student in student_data:
#         if student["name"].lower()== name:
#             print(f"Name:{student['name']} Age:{student['age']} Score:{student['score']}")
#             found=True
#             break
#     if not found:
#         print("Student not found")
# def delete_student():
#     delete_name=input("Enter the name:").strip().lower()
#     found=False
#     for i,student in enumerate(student_data):
#         if student['name'].lower()==delete_name:
#             print(f"Name:{student['name']}, Age:{student['age']} ,Score:{student['score']}")
#             del student_data[i]
#             print("Delete Sucessfully")
#             return
#     if not found:
#         print("Student not found")
            
# while True:
#     print("=====================================")
#     print("Welcome to the Student Record System")
#     print("=====================================")
#     print("1.Add student")
#     print("2.Show all students")
#     print("3.Search student by name")
#     print("4.Delete student")
#     print("5.Exit")
#     try:
#         choice = int(input("Enter your choice: "))
#     except ValueError:
#         print("Invalid choice. Please choose a valid option.")
#         continue
#     if choice == 1:
#         add_student()
#     elif choice == 2:
#         show_all_students()
#     elif choice == 3:
#         search_name()
#     elif choice == 4:
#         delete_student()
#     elif choice == 5:
#         print("Exciting the system")
#         break
#     else:
#         print("Invalid choice. Please choose a valid option.")


#            Guess game
# import random
# def guess_game():
#     secret_number=random.randint(1,50)
#     attempt=7
#     print("Welcome to the Guess Game")
#     print("I am thinking of a number between 1 and 50")
#     print(f"You have  {attempt} attempt to guess it.")
#     while attempt>0:
#         try:
#             number = int(input("Enter the number:"))
#         except ValueError:
#             print("Invalid input! Please enter a valid integer.")
#             continue
#         if number==secret_number:
#             print(f"Wow! You win the game.")
#             break
#         elif number>secret_number:
#             print("Too high")
#         else:
#             print("Too low")
#         attempt-=1
#         print(f"You have {attempt} attempt left.")
#         if attempt==0:
#             print(f"Game over! The number was {secret_number}")
            
# guess_game()
        
        
# questions = [
#     {
#         "question": "What is the capital of France?",
#         "options": {"a": "Berlin", "b": "Madrid", "c": "Paris", "d": "Rome"},
#         "answer": "c"
#     },
#     {
#         "question": "Who is founder of PTM?",
#         "options": {"a": "Mohsin Dawar", "b": "Manzoor Pashteen", "c": "Ali Wazir", "d": "Muhammad Ali"},
#         "answer": "b"
#     },
#     {
#         "question": "2+2=___",
#         "options": {"a": "2", "b": "3", "c": "4", "d": "5"},
#         "answer": "c"
#     },
#     {
#         "question": "What is the largest planet in our solar system?",
#         "options": {"a": "Earth", "b": "Saturn", "c": "Mars", "d": "Jupiter"},
#         "answer": "d"
#     },
#     {
#         "question": "What is the capital of Pakistan?",
#         "options": {"a": "Islamabad", "b": "Karachi", "c": "Peshawar", "d": "Lahore"},
#         "answer": "a"
#     }
# ]
# def quiz_game():
#     score = 0
#     for q in questions:
#         print(f"\n Question: {q['question']}")
#         for key,value in q['options'].items():
#             print(f"{key}: {value}")
#         answers = input("Enter your answer: ")
#         if answers.lower() == q['answer'].lower():
#                 print("Correct answer!")
#                 score += 1
#         else:
#                 print(f"Wrong! correct answer is {q['answer']}")
#     print(f"Your score is {score} out of {len(questions)}")
       
        
# quiz_game()
    

# To do list Manager
# tasks = [
#     {"task": "Finish math homework", "completed": False},
#     {"task": "Finish reading book", "completed": True},
# ]

# def add_task():
#     new_task = input("Enter new task: ")
#     tasks.append({"task": new_task, "completed": False})
#     print("Task added successfully!")

# def show_task():
#     if not tasks:
#         print("No tasks available.")
#         return
#     print("\n Task List:")
#     for i, task in enumerate(tasks, 1):
#         if task["completed"]:
#             print(f"{i}. {task['task']}  (Completed)")
#         else:
#             print(f"{i}. {task['task']}  (Pending)")
            
# def mark_task_status():
#     show_task()  

#     try:
#         task_number = int(input("Enter task number you want to update: "))
#         if 1 <= task_number <= len(tasks):
#             status_input = input("Mark as (c)omplete or (i)ncomplete? ").lower()
#             if status_input == "c":
#                 tasks[task_number - 1]["completed"] = True
#                 print(" Task marked as Completed!")
#             elif status_input == "i":
#                 tasks[task_number - 1]["completed"] = False
#                 print(" Task marked as Incomplete!")
#             else:
#                 print(" Invalid input. Type 'c' or 'i'.")
#         else:
#             print(" Invalid task number.")
#     except ValueError:
#         print(" Please enter a valid number.")

# def delete_task():
#     try:
#         task_number=int(input("Enter the task number to delete:"))
#         if 1<=task_number<=len(tasks):
#             deleted=tasks.pop(task_number-1)
#             print(f"Deleted:{deleted['task']}")
#         else:
#             print("Invalid task number.")
#     except ValueError:
#         print("Please enter a valid task number.")    
# # Menu
# while True:
#     print("\n Task Manager")
#     print("1. Add task")
#     print("2. Show tasks")
#     print("3. Mark task completed")
#     print("4. Delete task")
#     print("5. Exit")
#     choice = input("Enter your choice: ")
#     if choice == "1":
#         add_task()
#     elif choice == "2":
#         show_task()
#     elif choice == "3":
#         mark_task_status()
#     elif choice == "4":
#         delete_task()
#     elif choice == "5":
#         print(" Exiting the task manager.")
#         break
#     else:
#         print(" Invalid choice. Please choose a valid option.")

    
        

# def main():
#     print("💥Welcome to the Adventure Game!")
#     name=input("Enter your name,brave warrior:")
#     print(f"Hello,{name}! Your journey begin now\n")
#     first_choice()
# def first_choice():
#     choice=input("You see two path:left or right?").lower()
#     if choice=="left":
#         treasure_room()
#     elif choice=="right":
#         monster_room()
#     else:
#         print("You stand still and a storm approaches... Game over! 😵")
# def treasure_room():
#     choice=input("You found a chest! Open it? (yes/no): ").lower()
#     if choice=="yes":
#         print("🎉 You found gold! You're rich! You win!")
#     else:
#         print("The chest disappears... You missed your chance! 💨")
# def monster_room():
#     choice=input("You see a monster! Run or fight? (run/fight): ").lower
#     if choice=="run":
#             print("You ran away safely... but lost your honor. 😅")
#     elif choice=="fight":
#          print("🗡️ You fought bravely and defeated the monster! You win!")
#     else:
#            print("Frozen in fear... The monster got you! Game over.")
# main()
    
    
    
    
aziz="When I come to home"
for i in range(100):
    print(aziz)
print("I will give you money....")
        
        
    