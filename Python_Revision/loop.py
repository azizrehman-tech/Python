# for i in range(5):
#     print("Hello World")
# print("--------------------")
# fruits = ["apple", "banana", "orange", "mango"]
# for fruit in fruits:
#     print(fruit)
# print("--------------------")

# name = "Python"
# for letter in name:
#     print(letter)
# print("--------------------")
# numbers = (10, 20, 30, 40)
# for number in numbers:
#     print(number*2)
# print("--------------------")
# colors = {"red", "green", "blue"}
# for color in colors:
#     print(color)
# print("--------------------")
# student = {"name": "Ali", "age": 20, "grade": "A"}
# for key , value in student.items():
#     print(f"{key}: {value}")
# print("--------------------")
# numbers = [15, 22, 8, 45, 31, 12]
# for num in numbers:
#     if num>20:
#         print(f"{num} is greater than 20")
#     else:
#         print(f"{num} is not greater than 20")
# print("--------------------")
# for i in range(0, 10, 2):
#     print(i)
# print("--------------------")
# sum=0
# for i in range(1, 6):
#     sum += i
# print(f"The sum of first 5 natural numbers is: {sum}")
# print("--------------------")
# num = 5
# for i in range(1, 11):
#     print(f"{num} x {i} = {num * i}")
# print("--------------------")
# # Basic While Loop:
# count=1
# while count<=5:
#     print(f"Count is: {count}")
#     count+=1
# print("--------------------")
# password="python123"
# user_input=""
# while user_input != password:
#     user_input=input("Enter the password:")
#     if user_input!=password:
#         print("Incorrect password, try again.")
    
# print("Access granted!")
# print("--------------------")
#  **  Menu *****
# choice=0
# while choice!=5:
#     print("1.Addition.")
#     print("2.Subtraction.")
#     print("3.Multiplication.")
#     print("4.Division.")
#     print("5.Exit.")
#     choice=int(input("Enter a choice:"))
#     match choice:
#         case 1:
#             print("You selected Addition.")
#         case 2:
#             print("You selected Subtraction.")
#         case 3:
#             print("You selected Multiplication.")
#         case 4:
#             print("You selected Division.")
#         case 5:
#             print("Exiting the menu.")

# numbers = [10, 20, 30, 40, 50]
# for num in numbers:
#     if num==30:
#         print("Found 30, stopping the loop.")
#         break
#     print(num)

# names=["Alice", "Bob", "Charlie", "David"]
# for name in names:
#     if name=="Charlie":
#             print("Stopping at  Charlie.")
#             break
#     print(name)

# for i in range(1, 11):
#     if i==5:
#         print("Skipping 5.")
#         continue
#     print(i)
# fruits = ["apple", "banana", "orange"]
# index=1
# for fruit in fruits:
#     print(f"Index: {index}, Fruit: {fruit}")
#     index+=1

# Hello=fruits = ["apple", "banana", "orange"]
# for index,fruit in enumerate(fruits,start=1):
#     print(f"Index: {index}, Fruit: {fruit}")
      
# names = ["Ali", "Sara", "Ahmed"]
# scores = [85, 92, 78]
# for name, score in zip(names,scores):
#     print(f"{name}: {score}")
            
# names = ["Ali", "Sara", "Ahmed"]
# ages = [20, 19, 21]
# grades = ["A", "B", "A"]
# for name,age,grade in zip(names,ages,grades):
#     print(f"Name: {name}, Age: {age}, Grade: {grade}")

# for i in range(1, 4):
#     for j in range(1, 4):
#         print(f"i={i}, j={j}")

# for i in range(1, 6):
#     for j in range(1, 6):
#         print(f"{i} x {j} = {i*j}")
#     print("---")

#Nested loop:

# for i in range(1,11):
#     for j in range(1,11):
#         print(f"{i} x {j} = {i*j}")
#     print("------------")

# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
# for row in matrix:
#     for element in row:
#         print(element, end=" ")
#     print()

#Pattern Printing:
# for i in range(1,6):
#     for j in range(i):
#         print("*", end=" ")
#     print()

# numbers = [1, 2, 3, 4, 5]
# double=[]
# for number in numbers:
#     double.append(number*2)
# print(double)

#**********************  PRACTICE LOOP********************************
# print("hello world",end="")
# print("Hello national hero")

# i=1
# while i<=5:
#     print("Aziz ur Rehman|",end=" ")
#     j=1
#     while j<=4:
#         print("Sohail Ahmad",end=" ")
#         j+=1
#     i+=1
#     print()

# for i in range(1,6):
#     print("Aziz ur Rehman|",end=" ")
#     for j in range(1,5):
#          print("Sohail Ahmad",end=" ")
#     print()
   
# names = ["Ali", "Sara", "Ahmed"]
# i=0
# while i<len(names):
#     print(names[i])
#     i+=1
       
        
# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ] 
# i=0
# while i<len(matrix):
#     j=0
#     while j<len(matrix):
#         print(matrix[i][j],end=" ")
#         j+=1
#     print()
#     i+=1

#Question 1
# for i in range(1,11):
#     print(i)
# for i in range(5,16):
#     print(i)
# for i in range(0,21,2):
#     print(i)
# for i in range(10,0,-1):
#     print(i)
    
#Question 2:
# fruits = ["apple", "banana", "orange", "mango", "grape"]
# for fruit in fruits:
#     print(fruit,"has ",len(fruit)," letter")
# for fruit in fruits:
#     if(len(fruit)>5):
#         print(fruit)
#Question 3
# numbers = [45, 67, 23, 89, 34, 56, 78, 12]
# sum=0
# average=0.0
# for i in numbers:
#     sum+=i
# print("Sum is:",sum)
# print("Average is: ",sum/len(numbers))
    
#Question 4:
# number=int(input("Enter the number: "))
# for i in range(1,11):
#     print(number,"x",i,"=",number*i)

#Question 5:
# words=input("Enter the words:").strip().lower()
# count=0
# for word in words:
#     if word in "aeiou":
#         count+=1
#         print(word,end=" ")
# print()
# print(words,"have ",count," vowels")

#Question 6:
# password= "secure123"
# attempt=0
# pas=input("Enter the password:")
# while pas!=password:
#         attempt+=1
#         print("Attempt :",attempt,"Wrong password! Try again..")
#         if attempt==3:
#             print("Account locked!,due to multiple attempts:")
#             break
#         pas=input("Enter the password:")

# if pas==password:
#     print("Access Granted....")

#Question 7:
# scores = {
#     "Ali": 85,
#     "Sara": 92,
#     "Ahmed": 78,
#     "Fatima": 95,
#     "Zain": 67
# }
# highest_name=""
# highest_score=0
# count=0
# for name,score in scores.items():
#     print(f"Name: {name} || Score: {score}")
#     if score>=80:
#         count+=1
#     if score> highest_score:
#         highest_score=score
#         highest_name=name
    
#     if score <=70:
#         print("Below 70 ",name)

# print("Highest marks:",highest_name," with ",highest_score)
# print("Above student than 80 :",count)

#Question 8:
# cities = ["Dubai", "Abu Dhabi", "Sharjah", "Ajman", "Ras Al Khaimah"]
# for i , city in enumerate(cities,1):
#     print(f"{i}.{city}")
# #Question 9
# for i in range(1,20):
#     if i%3==0:
#         continue
#     else:
#         if i<15:
#             print(i)
    
#Question 10
# total=0
# products = ["Laptop", "Mouse", "Keyboard", "Monitor"]
# prices = [1000, 25, 75, 300]
# quantities = [5, 50, 30, 10]
# for product,price,qty in zip(products,prices,quantities):
#     subtotal=price*qty
#     print(f"Product:{product},Price:{price},Quantiy:{qty},total per product:{subtotal}")
#     total+=price*qty

# print("The total is:",total)

#Queation 11
# for i in range(1,6):
#     for j in range(i):
#         print(j+1,end=" ")
#     print()
# print("-------------")
# for i in range(1,6):
#     for j in range(i):
#         print(i,end=" ")
#     print()
# for i in range(5,0,-1):
#     for j in range(i):
#         print("*",end=" ")
#     print()

#Question 12
# num=int(input("Enter the number:"))
# is_prime=True
# if num<=1:
#     print("greater than 1 or positive number..")
# for i in range(2,num):
#     if num%i==0:
#         is_prime=False
#         print(f"The {num} is not prime..")
#         break
# if is_prime:
#     print(f"The {num} is prime")
        
#Question 13
numbers = [10, 20, 30, 40, 50]
reverse=[]
# for number in numbers:
#     reverse.append(number)
# reverse.reverse()
# print(reverse)
#another way 
# for i in range(len(numbers)-1,-1,-1):
#     reverse.append(numbers[i])
# print(reverse)
    
# Question 14
# avg_max=0
# top_student=""
# students = {
#     "Ali": {"age": 20, "grades": [85, 90, 78]},
#     "Sara": {"age": 19, "grades": [92, 88, 95]},
#     "Ahmed": {"age": 21, "grades": [78, 82, 75]}
# }
# for name,info in students.items():
#     print(f"{name} (age {info['age']}) _ Average:{sum(info['grades'])/len(info['grades']):.2f}")
#     avg=sum(info['grades'])/len(info['grades'])
#     if avg > avg_max:
#         avg_max=avg
#         top_student=name
# print(f"Top studet {top_student} with {avg_max :.2f}")

#Question 15
# secret_number=42
# attempt=0
# while True:
#     attempt += 1
#     user=int(input("Enter the number:"))
#     if user>secret_number:
#         print("Too high...")

#     elif user <secret_number:
#         print("Too low...")
       
#     else:
#         print("You gusess the correct option..")
#         break
# print("Total attempt is:",attempt)

#Question 16
# a = 0
# b = 1
# print(a, end=" ")
# for i in range(9):
#     print(b, end=" ")
#     next = a + b
#     a = b
#     b = next

#Question 17
# numbers = [1, 2, 3, 2, 4, 1, 5, 3, 6, 4, 7, 5]
# empty_list=[]
# for number in numbers:
#     if number not in empty_list:
#         empty_list.append(number)
#     # else:                          just to check
#     #     empty_list.remove(number)
# print(empty_list)

#Question 18
# sentence = "python is great and python is fun python is powerful"
# for word in sentence.split():
#     print(word,":",len(word))
#Question 19:
# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
# for row in matrix:
#     for element in row:
#         print(element,end=" ")
#     print()
# row_sum=[]
# for row in matrix:
#     row_sum.append(sum(row))
# print(row_sum)
# col_sum=[]
# nums_col=len(matrix[0])
# for col in range(nums_col):
#     total=0
#     for row in matrix:
#         total+=row[col]
#     col_sum.append(total)
# print(col_sum)
# max_number=[0][0]
# for row in matrix:
#     for element in row:
#         if element > max_number:
#             max_number=element
# print("Maximum: ",max_number)

#Questiion 20

# tasks=[]
# while True:
#     print("1. Add task")
#     print("2. View all tasks")
#     print("3. Remove task")
#     print("4. Exit")
#     choice=int(input("Enter your choice:"))
#     match choice:
#         case 1:
#             new_task=input("Add your task:")
#             tasks.append(new_task)
#             print(new_task," add sucessfully...")
#         case 2:
#             if not tasks:
#                 print("No task available.")
#             print("\n---Task Lists---")
#             for i ,task in enumerate(tasks,1):
#                 print(f"{i}.{task}")
#             print("--------------")
#         case 3:
#             task_remove=input("Enter the task to remove:")
#             for task in tasks:
#                 if task_remove in task:
#                     tasks.remove(task_remove)
#                     print(task_remove,"Remove sucessfully...")
#                 else:
#                     print("Not found.")
#             print("-------------")
#         case 4:
#             print("Exit the program.")
#             break
#         case _:
#             print("Invalid Choice.")
                
                
# sentence = "python is great and python is fun python is powerful"
# words = sentence.split()
# word_count = {}

# for word in words:
#     if word in word_count:
#         word_count[word] += 1
#     else:
#         word_count[word] = 1

# for word, count in word_count.items():
#     print(f"{word}: {count}")
   
