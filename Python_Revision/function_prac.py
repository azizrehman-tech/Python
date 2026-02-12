#Question 1
# def print_welcome():
#     print("Welcome to python Fuction.")
# def print_star():
#     print("*"*50)
# def header():
#     print_star()
#     print("Welcome to My Program")
#     print_star()
# header()

#Question 2
# def get_user(name):
#     print(f"Hello,{name}!")
# def square(num):
#     return num**2
# def n_times(n, message="Python"):
#     for num in range(n):
#         print(message)

# value=square(5)
# print(value)
# get_user("Aziz")

# n_times(3,"Aziz ur Rehman")
#Question no 3
# def add(a,b):
#     return a+b
# def multiply(a,b):
#     return a*b
# def get_full_name(first,last):
#     return first +" "+last

# result1 = add(10, 5)
# result2 = multiply(4, 7)
# result3 = get_full_name("Aziz", "Rehman")
# print(result1)
# print(result2)
# print(result3)

#Question no 4
# def celsius_to_fahrenheit(celsius):
#     fahrenheit=(celsius * 9/5) + 32
#     return fahrenheit
# def fahrenheit_to_celsius(fahrenheit):
#     celsius=(fahrenheit - 32) * 5/9
#     return celsius
# print(celsius_to_fahrenheit(25)) 
# print(fahrenheit_to_celsius(77))

#Question no 5:
# def is_even(num):
#     if num%2==0:
#         return True
#     else:
#         return False
    
# def check_even_odd(number):
    
#     if is_even(number):
#         print("Number is even.")
#     else:
#         print("Number is odd.")
        
# check_even_odd(4)
# check_even_odd(7)
# check_even_odd(10)
# check_even_odd(15)

#Question no 6
# def calculate_grade(score):
    
#     if score >= 90:
#         return "A"
#     elif score >=80:
#         return "B"
#     elif score >= 70:
#         return "C"
#     elif score >= 60:
#         return "D"
#     else:
#         return "F"
    
# def process_student(name, score):
#     grade=calculate_grade(score)
#     print(f"{name} scored {score} and got grade {grade}")
   
    
# process_student("Ali", 85)
# process_student("Sara", 92)
# process_student("Ahmed", 67)

#Question no 7:
# def get_list_stats(numbers):
#     maximum=max(numbers)
#     minimum=min(numbers)
#     average=sum(numbers)/len(numbers)
#     return maximum,minimum,average

# nums = [45, 67, 23, 89, 34, 56, 78]
# maxi,mini,avg=get_list_stats(nums)

# print(f"Maxi: {maxi}, Mini: {mini}, Average: {avg:.2f}")

#Question no 8
# def create_email(username, domain="gmail.com"):
#     return username+domain

# print(create_email("aziz") )
# print(create_email("sara", "yahoo.com"))
# print(create_email("ahmed", "outlook.com"))
    
#Question 9
# def validate_password(password):
#     pass_len=len(password)
#     has_upper = False
#     has_digit = False
#     if pass_len < 8:
#         return False
    
#     for ch in password:
        
#         if ch.isupper():
#             has_upper = True
       
#         if ch.isdigit():
#              has_digit = True
             
#     if has_upper and has_digit:
#         return True
#     else:
#         return False


# def check_password(password):
#     if validate_password(password):
#         print("Strong password")
#     else:
#         print("Weak password")
# check_password("Hello123")    
# check_password("weak")        
# check_password("STRONGPASS1") 
# check_password("abcDEF12")

#Question no 10
# def add(a,b):
#     return a+b

# def subtract(a,b):
#     return a-b

# def multiply(a,b):
#     return a*b

# def divide(a,b):
#     if b!=0:
#         return a/b
#     else:
#         return "Error! Division by zero is not allowed"
    
# def calculator(a, b, operation):
#     if operation == "add":
#         return add(a, b)
#     elif operation == "subtract":
#         return subtract(a, b)
#     elif operation == "multiply":
#         return multiply(a, b)
#     elif operation == "divide":
#         return divide(a, b)
#     else:
#         return "Invalid operation"


# print(calculator(10, 5, "add")) 
# print(calculator(10, 5, "divide")) 

#Question 11
# def  find_maximum(*numbers):
#     maxi_num=0
    
#     for number in numbers:
#         if number>maxi_num:
#             maxi_num=number
#     return maxi_num

# print(find_maximum(3, 7, 2, 9, 1))
# print(find_maximum(45, 23, 67))
# print(find_maximum(5))
        
#Question no 12
# def count_vowels(text):
#     count=0
#     text_vowel=text.lower()
    
#     for texts in text_vowel:
#         if texts in "aeiou":
#             count+=1
#     return count

# def analyze_text(text):
#     consonant=0
#     total_char=len(text)
#     vowels = count_vowels(text)
#     for ch in text:
#         if ch.isalpha() and ch not in "aeiou":
#             consonant+=1
#     return total_char,vowels,consonant

# total, vowels, consonants = analyze_text("Hello World")
# print(f"Total length: {total}, Vowels: {vowels}, Consonants: {consonants}")

#Question 13
# def create_student(**details):
#     for key,value in details.items():
#         print(f"{key}:{value}")
    
    
# create_student(name="Aziz", age=23, grade="A", city="Peshawar")
    
#Question 14
# def fibonacci(n):
#     fib_numbers = []
#     a = 0
#     b = 1

#     for i in range(n):
#         fib_numbers.append(a)
#         next = a + b
#         a = b
#         b = next

#     return fib_numbers

# print(fibonacci(10))

#Question 15
# def is_divisible(number, divisor):
#     if number%divisor==0:
#         return True
#     else:
#         return False

# def is_prime(number):
#     if number<=1:
#         return False
    
#     for i in range(2,number):
#         if is_divisible(number, i):
#             return False
        
#     return True
# def get_primes(start, end):
#     primes=[]
#     for num in range(start,end+1):
#         if is_prime(num):
#             primes.append(num)
#     return primes

# print(get_primes(1, 20))

#Question 16
# def calculate_subtotal(price, quantity):
#     return price*quantity

# def apply_discount(amount, discount_percent):
#     discount_amount = amount * (discount_percent / 100) 
#     final_amount = amount - discount_amount
#     return final_amount, discount_amount

# def calculate_tax(amount, tax_rate=0.05):
#     return amount * tax_rate

# def process_order(items):
#     total=0
#     for item in items:
#         subtotal = calculate_subtotal(item['price'], item['qty'])
#         total+=subtotal
#     if total > 1000:
#         final_amount,discount=apply_discount(total, 10)
#     else:
#         final_amount=total
#         discount=0
    
#     tax = calculate_tax(final_amount)
#     grand_total = final_amount + tax
#     return total, discount, tax, grand_total

# cart = [
#     {"name": "Laptop", "price": 1000, "qty": 1},
#     {"name": "Mouse", "price": 25, "qty": 2},
#     {"name": "Keyboard", "price": 75, "qty": 1}
# ]

# total, discount, tax, grand_total = process_order(cart)

# print(f"Subtotal: ${total:.2f}")
# print(f"Discount: ${discount:.2f}")
# print(f"Tax: ${tax:.2f}")
# print(f"Grand Total: ${grand_total:.2f}")
    
#Question 17
# def calculate_average(grades):
    
#     return sum(grades)/len(grades)  

# def get_letter_grade(average):
#     if average >= 90:
#         return "A"
#     elif average >= 80:
#         return "B"
#     elif average >= 70:
#         return "C"
#     elif average >= 60:
#         return "D"
#     else:
#         return "F"
    
# def is_passing(average,passing_grade=60):
#     return average >= passing_grade

# def generate_report(name, grades):
#     average = calculate_average(grades)
#     letter = get_letter_grade(average)
#     status = "Pass" if is_passing(average) else "Fail"
    
#     return {
#         "name": name,
#         "grades": grades,
#         "average": round(average, 2),
#         "letter_grade": letter,
#         "status": status
#     }

# def  process_class(students):
#     reports = []
#     total_avg_sum = 0
#     passed = 0
#     failed = 0
#     for student in students:
        
#         report = generate_report(student["name"], student["grades"])
#         reports.append(report)

#         total_avg_sum += report["average"]

#         if report["status"] == "Pass":
#          passed += 1
#         else:
#          failed += 1

#     # Class summary
#     class_average = total_avg_sum / len(students)

#     print("\n===== CLASS SUMMARY =====")
#     print(f"Total Students: {len(students)}")
#     print(f"Passed: {passed}")
#     print(f"Failed: {failed}")
#     print(f"Class Average: {class_average:.2f}")
#     print("==========================\n")

#     return reports

# class_data = [
#     {"name": "Ali", "grades": [85, 90, 78, 88]},
#     {"name": "Sara", "grades": [92, 88, 95, 90]},
#     {"name": "Ahmed", "grades": [56, 62, 58, 54]},
#     {"name": "Fatima", "grades": [78, 82, 75, 80]}
# ]

# reports = process_class(class_data)

# for r in reports:
#     print(r)
    
    
#Question no 18
# def count_words(text):
#     words = text.split()
#     return len(words)

# def count_sentences(text):
#     return text.count('.') + text.count('!') + text.count('?')

# def find_longest_word(text):
#     words = text.replace('.', '').replace('!', '').replace('?', '').split()
#     longest = ""
#     for word in words:
#         if len(word) > len(longest):
#             longest = word
#     return longest

# def get_word_frequency(text):
#     text = text.lower()
#     words = text.replace('.', '').replace('!', '').replace('?', '').split()
#     freq = {}
#     for w in words:
#         if w in freq:
#             freq[w] += 1
#         else:
#             freq[w] = 1
#     return freq

# def analyze_text(text):
#     return {
#         "total_words": count_words(text),
#         "total_sentences": count_sentences(text),
#         "longest_word": find_longest_word(text),
#         "frequency": get_word_frequency(text)
#     }

# text = "Python is great. Python is powerful. Python is fun!"
# analysis = analyze_text(text)
# print(analysis)


# ********************************************************************
# #********************************* Project *************************
# ********************************************************************

# def generate_report(name,score):
#     if score >= 90:
#         grade="A"
#     elif score >= 80:
#         grade="B"
#     elif score >=70:
#         grade="C"
#     elif score >=60:
#         grade="D"
#     else:
#         grade="F"
#     return f"{name} has score {score} and got {grade}."

# students = [("Ali", 82), ("Sara", 93), ("Zain", 59), ("Nora", 35)]
# for name,score in students:
#     report=(generate_report(name,score))
#     print(report)

# def generate_report(students):
#     report=[]
#     for name,score in students:
#         if score >= 90:
#             grade="A"
#         elif score >= 80:
#             grade="B"
#         elif score >=70:
#             grade="C"
#         elif score >=60:
#             grade="D"
#         else:
#             grade="F"
#         report.append(f"{name} has score {score} and got {grade}.")
#     return "\n".join(report)

# students = [("Ali", 82), ("Sara", 93), ("Zain", 59), ("Nora", 35)]
# print(generate_report(students))

#*******************************************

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
# while True:
#     print("==============================")
#     print("simple calculator")
#     print("1.Addition")
#     print("2.Subtraction")
#     print("3.Multiplication")
#     print("4.Division")
#     print("5.Remainder")
#     print("6.Exit")
#     print("==============================")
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

# def add(num1, num2):
#     return num1 + num2

# def subtract(num1, num2):
#     return num1 - num2

# def multiply(num1, num2):
#     return num1 * num2

# def divide(num1, num2):
#     if num2 != 0:
#         return num1 / num2
#     else:
#         return "Error! Division by zero."

# def remainder(num1, num2):
#     return num1 % num2

# def get_numbers():
#     num1 = float(input("Enter first number: "))
#     num2 = float(input("Enter second number: "))
#     return num1, num2

# while True:
#     print("==============================")
#     print("   SIMPLE CALCULATOR")
#     print("1. Addition")
#     print("2. Subtraction")
#     print("3. Multiplication")
#     print("4. Division")
#     print("5. Remainder")
#     print("6. Exit")
#     print("==============================")

#     try:
#         choice = int(input("Enter your choice (1-6): "))
#     except ValueError:
#         print("Invalid input! Please enter a number.")
#         continue

#     match choice:
#         case 1:
#             num1, num2 = get_numbers()
#             print(f"{num1} + {num2} = {add(num1, num2)}")

#         case 2:
#             num1, num2 = get_numbers()
#             print(f"{num1} - {num2} = {subtract(num1, num2)}")

#         case 3:
#             num1, num2 = get_numbers()
#             print(f"{num1} * {num2} = {multiply(num1, num2)}")

#         case 4:
#             num1, num2 = get_numbers()
#             print(f"{num1} / {num2} = {divide(num1, num2)}")

#         case 5:
#             num1, num2 = get_numbers()
#             print(f"{num1} % {num2} = {remainder(num1, num2)}")

#         case 6:
#             print("Exiting calculator...")
#             break

#         case _:
#             print("Invalid choice! Please choose 1–6.")

        
#**************************
 #Student Record system
#  *************************
# student_data=[] 
# def add_student():
#     while True:
#         name=input("Enter your name:").strip().lower()
#         if not name.isalpha():
#             print("Plz enter the letters.")
#             continue
        
#         age_input=input("Enter your age:")
#         if not age_input.isdigit():
#             print("Plz enter the number.")
#             continue
#         age = int(age_input)
        
#         score_input=input("Enter the score:")
#         if not score_input.isdigit():
#             print("Plz enter the number.")
#             continue
#         score=float(score_input)
        
#         break
    
#     students={
#         "name":name,
#         "age":age,
#         "score":score
#     }
    
#     student_data.append(students)
#     print("Student add successfully.")
    
# def show_student():
#     if not student_data:
#         print("No students in the list.")
#     else:
#         for i,student in enumerate(student_data,1):
#             print(f"{i}.{student['name']}, {student['age']}, {student['score']}")
            
# def search_student():
#     choice=input("Search by name or number:").lower()
#     if choice=="name":
#         name = input("Enter student name to search: ").strip().lower()
#         found=False
        
#         for student in student_data:
#             if student['name'].lower()==name:
#                 print(f"Name:{student['name']} Age:{student['age']} Score:{student['score']}")
#                 found=True
#                 break
        
        
#         if not found:
#             print("Student not found")
        
        
#     elif choice=="number":
#         show_student()
        
#         try:
#             number = int(input("Enter the student number to view: ").strip())
#         except ValueError:
#             print("Please enter a valid integer.")
#             return
        
#         if 1 <= number <= len(student_data):
#             s = student_data[number - 1]  # convert 1-based number to 0-based index
#             print(f"Name: {s['name']}  Age: {s['age']}  Score: {s['score']}")
#         else:
#             print("Number out of range.")
            

#     else:
#         print("Invalid choice. Please type 'name' or 'number'.")
        
        
# def delete_student():
#     show_student()
#     while True:
#         try:
#             number=int(input("Enter a book number you want to delete:"))
#             if 1<=number<=len(student_data):
#                 deleted=student_data.pop(number-1)
#                 print(f"Deleted:{deleted['name']}, {deleted['age']}, {deleted['score']} ")
#                 break
#             else:
#                 print("Invalid  number!")
#         except ValueError:
#             print("Invalid input!Please enter a valid delete  number.")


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
#         show_student()
#     elif choice == 3:
#         search_student()
#     elif choice == 4:
#         delete_student()
#     elif choice == 5:
#         print("Exciting the system")
#         break
#     else:
#         print("Invalid choice. Please choose a valid option.")
    
#Guessing the game
# import random
# def guess_game():
#     secret_number=random.randint(1,50)
#     attempt=7
#     print("Welcome to the Guessing game.")
#     print("I am thinking of number between 1 to 50.")
#     print(f"You have  {attempt} attempt to guess it.")
#     while attempt>0:
#         try:
#             num=int(input("Enter the number:"))
#         except ValueError:
#             print("Invalid input! Please enter a valid integer.")
#         if num==secret_number:
#             print(f"You guess the number {secret_number}.")
#             break
#         elif num > secret_number:
#             print("Too high.")
#         else:
#             print("Too low.")
#         attempt-=1
#         print(f"You have {attempt} attempt left.")
#         if attempt==0:
#             print(f"Game over! The number was {secret_number}")
        
            
# guess_game()        
        

#*********************guiz game******************
# questions=[
#     {
#         "question":"What is the capital of pakistan?",
#         "options":{"a":"Lahore","b":"Karachi","c":"Peshawar","d":"Islamabad"},
#         "answer":"d"
#     },
#     {
#         "question":"Who is the founder of pakistan?",
#         "options":{"a":"Muhammmad Ali jinnah","b":"Allama Iqbal","c":"Aziz khan","d":"Sohail Ahmad"},
#         "answer":"a"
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

# def guiz_game():
#     score=0
#     for q in questions:
#         print("\n Question:",q['question'])
#         for key,value in q['options'].items():
#             print(f"{key} : {value}")
#         answer=input("Enter your answer:").lower()
#         if answer==q['answer'].lower():
#             print("Correct answer.")
#             score+=1
#         else:
#             print("Wrong answer!The correct answer is ",q['answer'])
#     print(f"Your score is {score} out of {len(questions)}")
    
# guiz_game()

#             TodO List      
# tasks=[
#     {"task":"Finish math homework","completed":True},
#     {"task":"Playing cricket","completed":False}
# ]

# def add_task():
#     new_task=input("Enter new task:")
#     if not new_task:
#         print("Task cannot be empty.")
#         return
#     tasks.append({"task":new_task,"completed":False})
#     print("Task add sucessfully.")
    
# def show_task():
#     if not tasks:
#         print("No task available.")
#         return
#     print("\n Task lists:")
#     for i, task in enumerate(tasks,1):
#         status = "completed" if task['completed'] else "pending"
#         print(f"{i}. {task['task']} ({status})")
# def update_task():
#     if not tasks:
#         print("No tasks to update.")
#         return
#     show_task()
#     try:
#         number=int(input("Enter the number to update."))
#         if 1<=number<=len(tasks):
#             status_input=input("Mark as (c)omplete or (i)ncomplete? ").lower()
#             if status_input=="c":
#                 tasks[number-1]['completed']=True
#                 print("Task marked as Completed!")
#             elif status_input=="i":
#                 tasks[number-1]=False
#                 print("Task mark as Incompleted!")
#             else:
#                 print(" Invalid input. Type 'c' or 'i'.")
#         else:
#             print("Invalid task number.")
            
#     except ValueError:
#         print(" Please enter a valid number.")
        
# def delete_task():
#     if not tasks:
#         print("No tasks to delete.")
#         return
#     show_task()
#     try:
#         number=int(input("Enter the task number to delete."))
#         if 1<= number <=len(tasks):
#             deleted=tasks.pop(number-1)
#             print(f"Deleted:{deleted['task']}")
#         else:
#              print("Invalid task number.")
            
#     except ValueError:
#          print(" Please enter a valid number.")
         
# def search_task():
#     name=input("Enter the task to search:").strip().lower()
#     found=False
#     for task in tasks:
#         if task['task']==name:
#             status="Completed" if task['completed'] else "Pending"
#             print(f"{task['task']}, {status}")
#             found=True
#             break
#     if not found:
#         print("Task not found.")
            
        
# while True:
#     print("\n Task Manager")
#     print("1. Add task")
#     print("2. Show tasks")
#     print("3. Mark task completed")
#     print("4. Delete task")
#     print("5.Search task")
#     print("6. Exit")  
#     try:
#         choice=int(input("Enter the choice:"))
#         if choice == "1":
#             add_task()
#         elif choice == "2":
#             show_task()
#         elif choice == "3":
#             update_task()
#         elif choice == "4":
#             delete_task()
#         elif choice == "5":
#             search_task()
#         elif choice==6:
#             print("Exiting the program.")
#             break
#         else:
#             print(" Invalid choice. Please choose a valid option.")
#     except ValueError:
#         print("Enter the number")

# game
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
        

#**********************Expense Tracker****************
# expenses=[
#     {"amount":500,"category":"Food","note":"lunch with friends"}
# ]   
 
# def add_expenses():
#     while True:
#         try:
#             new_amount=float(input("Enter the amount:"))
#             if new_amount<=0:
#                 print("Enter number greater than 0.")
#                 continue
#             break
#         except ValueError:
#             print("Enter the number.")
    
#     while True:
#         new_category=input("Enter the category:").lower()
#         if not new_category.isalpha():
#             print("Invalid category. Please enter a letter only.")
#             continue
#         break
    
#     new_note=input("Enter the new note:").lower()
#     expenses.append({"amount":new_amount,"category":new_category,"note":new_note})
#     print("Expense added successfully!")


# def view_expenses():
#     if not expenses:
#         print("No expenses available.")
#         return
#     print("\n Expenses Lists:")
    
#     for i,expense in enumerate(expenses,1):
#         print(f"{i}.Amount:${expense['amount']}, Category:{expense['category']}, Note:{expense['note']}")
        
# def view_total():
#     if not expenses:
#         print("No expenses to display!")
    
#     total=0
#     for exp in expenses:
#         total+=exp['amount']
#     print(f"Total expenses: ${total}")
    
# def delete_expense():
#     if not expenses:
#         print("No expenses to delete!")
#         return
#     view_expenses()
    
#     try:
#         number=int(input("Enter the number of expense to delete:"))
#         if 1<= number <=len(expenses):
#             deleted=expenses.pop(number-1)
#             print(f"Deleted:${deleted['amount']},{deleted['category']},{deleted['note']}")
#             print("Expense deleted successfully!")
#         else:
#             print("Invalid expense number!")
#     except ValueError:
#           print("Invalid input!Please enter a valid number.")
          
# def view_total_by_category():
#     # category = input("Enter category to check total: ").lower()
#     # total = sum(exp['amount'] for exp in expenses if exp['category'] == category)
#     # print(f"Total spent on {category}: ${total}")
#     category = input("Enter category to check total: ").lower()
#     total = 0  
#     for expense in expenses:
#         if expense["category"] == category:
#             total += expense["amount"]  

#     print(f"Total spent on {category}: ${total}")
          
# while True:
#     print("===================================================")
#     print("Welcome to the expense tracker App (Budget Manager):")
#     print("===================================================")
#     print("1.Add Expense")
#     print("2. View Expenses")
#     print("3. View Total Spent")
#     print("4. view_total_by_category")
#     print("5. Delete Expense")
#     print("6. Exit")
#     try:
#        choice=int(input("Enter your choice(1-5):"))
#     except ValueError:
#         print("Invalid input!Please enter a valid number.")
#         continue
#     match choice:
#         case 1:
#             add_expenses()
#         case 2: 
#             view_expenses()
#         case 3:
#             view_total()
#         case 4:
#             view_total_by_category()
#         case 5:
#             delete_expense()
#         case 6:
#             print("Exiting the app. Goodbye!")
#             break
#         case _:
#             print("Invalid choice! Please enter a valid choice (1-5).")
            
     
        
    
        
            
        
    
# while True:
#     print("===================================================")
#     print("Welcome to the expense tracker App (Budget Manager):")
#     print("===================================================")
#     print("1.Add Expense")
#     print("2. View Expenses")
#     print("3. View Total Spent")
#     print("4. view_total_by_category")
#     print("5. Delete Expense")
#     print("6. Exit")
        
        
#**********phone Book********
# contacts = [
#     {"name": "Ali", "phone": "03451234567", "email": "ali@example.com"}
# ]
# def add_contact():
#     while True:
#         new_name = input("Enter the name: ").lower()
#         if not new_name.isalpha():
#             print("Invalid input! Name should only contain letters.")
#             continue
#         else:
#             break
        
#     while True:
#         new_phone = input("Enter the phone number: ")
#         if not new_phone.isdigit():
#             print("Invalid input! Phone number should only contain digits.")
#             continue
#         if len(new_phone) != 11:
#             print(" Invalid input! Phone number should be 11 digits long.")
#             continue
#         break
#     while True:
#         new_email=input("Enter the email:")
#         if not ("@" in new_email and "." in new_email):
#             print("Invalid email! Please enter a valid email address.")
#             continue
    
#         break
#     contacts.append({"name":new_name,"phone":new_phone,"email":new_email})
#     print("Contact added successfully!")
    
# def view_contacts():
#     if not contacts:
#         print("contacts not avaialble.")
#         return
#     print("📒 Your Contacts:")
#     for i,contact in enumerate(contacts,1):
#         print(f"{i}.Name:{contact['name']}, Phone:{contact['phone']}, Email:{contact['email']}")

# def search_by_name():
#     search_name=input("Enter the name to search:").lower()
#     found=False
#     for contact in contacts:
#         if contact['name']==search_name:
#             print(f"Name:{contact['name']}, Phone:{contact['phone']}, Email:{contact['email']}")
#             found=True
#             break
#     if not found:
#         print("Contact not found!")
    
# def delete_contact():
#     if not contacts:
#         print("No contacts available!")
#         return
#     view_contacts()
#     while True:
#         try:
#             contact_number=int(input("Enter the contact number to delete:"))
#             if 1<= contact_number<=len(contacts):
#                 deleted=contacts.pop(contact_number-1)
#                 print(f"Deleted:{deleted['name']},{deleted['phone']},{deleted['email']}")
#                 break
#             else:
#                 print("Invalid contact number!")
#         except ValueError:
#             print("Invalid input!")
            
# while True:
#     print("=======================================================")
#     print("💥Welcome to the contact Book App (Digital Phone Book):")
#     print("=======================================================")
#     print("1. Add contact")
#     print("2. View contacts")
#     print("3. Search by name")
#     print("4. Delete contact")
#     print("5. Exit")
#     try:
#        choice=int(input("Enter your choice:"))
#     except ValueError:
#        print("Invalid input!")
#        continue
#     if choice==1:
#         add_contact()
#     elif choice==2:
#         view_contacts()
#     elif choice==3:
#         search_by_name()
#     elif choice==4:
#         delete_contact()
#     elif choice==5:
#         print("Exiting the app...")
#         break
#     else:
#         print("Invalid choice!")
    
    
#        Library Book Management System
# library = [
#     {"title": "Python Basics", "author": "Ali Khan", "year": 2022, "borrowed": False}
# ]

# def add_book():
#     new_title=input("Enter the title of the book:")
#     if not new_title.isalpha():
#         print("Invalid Input! Plz enter alphabets.")
#     new_author=input("Enter the author of the book:")
#     while True:
#         try:
#             new_year=int(input("Enter the year of publication:"))
#             break
#         except ValueError:
#             print("Invalid input!Please enter a valid year.")
#     library.append({"title":new_title,"author":new_author,"year":new_year,"borrowed":False})
#     print("Book added successfully!")

# def view_books():
#     if not library:
#         print("No books in the library!")
#         return
#     print("📜List of all books:")
#     for i,book in enumerate(library,1):
#         status = "✔ Available" if not book["borrowed"] else "❌ Borrowed"
#         print(f"{i}. Title: {book['title']}")
#         print(f"   Author: {book['author']}")
#         print(f"   Year: {book['year']}")
#         print(f"   Status: {status}\n")

# def search_by_title():
#     search_name=input("Enter the title of the book you want to search:").lower()
#     found=False
#     for book in library:
#         if book['title'].lower()==search_name:
#             status="✔ Available" if not book["borrowed"] else "❌ Borrowed"
#             print("\n Book found!")
#             print(f"Title:{book['title']}")
#             print(f"Author:{book['author']}")
#             print(f"Year:{book['year']}")
#             print(f"Status:{status}")
#             found=True
#             break
#     if not found:
#         print("Book not found!")

# def delete_book():
#     view_books()
#     while True:
#         try:
#             number=int(input("Enter a book number you want to delete:"))
#             if 1<=number<=len(library):
#                 deleted=library.pop(number-1)
#                 print(f"Deleted:{deleted['title']}, {deleted['author']}, {deleted['year']},{deleted['borrowed']} ")
#                 break
#             else:
#                 print("Invalid book number!")
#         except ValueError:
#             print("Invalid input!Please enter a valid book number.")
            
# def toggle_borrow_status():
#     view_books()
#     try:
#         number=int(input("Enter the book number to update status: "))
#         if 1<=number<=len(library):
#             book=library[number-1]
#             if book["borrowed"]:
#                 book["borrowed"]=False
#                 print(f"You returned the book: {book['title']}")
#             else:
#                 book["borrowed"]=True
#                 print(f"You borrowed the book: {book['title']}")
#         else:
#             print("Invalid book number!")
#     except ValueError:
#         print("Invalid input!Please enter a valid book number.")

# while True:
#     print("=================================")
#     print(" Library Book Management System:")
#     print("=================================")
#     print("1.Add Book")
#     print("2.View all Books")
#     print("3.Search Book by title")
#     print("4.Delete Book")
#     print("5.Mark as Borrowed / Returned")
#     print("6.Exit")
#     try:
#         choice=int(input("Enter the choice(1-6):"))
#     except ValueError:
#         print("Invalid input!Please enter a valid choice.")
#         continue
#     match choice:
#         case 1:
#             add_book()
#         case 2:
#             view_books()
#         case 3:
#             search_by_title()
#         case 4:
#             delete_book()
#         case 5:
#             toggle_borrow_status()
#         case 6:
#             print("progam Ended!")
#             break
#         case _:
#             print("Invalid choice!Please enter a valid choice.")