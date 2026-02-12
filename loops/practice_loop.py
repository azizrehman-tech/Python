# number=[1,2,3,4,5]
# for numbers in number:
#     print(numbers*2)
# colors=("red","green","blue")  
# if "blue" in colors: 
#     print(f"Yes blue is in colore {colors}")
# else:
#     print(f"{colors} is not found")
 
    
# item=dict(apple=3,banana=4,orange=5)
# while item["apple"]>=0:
#     print(f"Apple count: {item['apple']}")
#     item["apple"] -= 1
#     if item["apple"]==0:
#         breakg
        
    
    
# word="hello"
# char_set=set(word[:4])
# if 'h' in char_set:
#     print(f"h is in {char_set}")
# else:
#     print(f"h is not in {char_set}")

# words=["cat","dog","fish","apple","banana"]
# for word in words:
#     if len(word)>3:
#         print(word)
#     else:
#         print(f"{word} is too short")

# student={
#     "Aziz": 85,
#     "Hitesh": 90,
#     "Aman": 78,
# }
# for name in student.keys():
#     score=student[name]
#     if score >= 80:
#         print(f"{name} Pass")
#     else:
#         print(f"{name} Fail")

# set1={3,4,5}
# set2=set()
# num=1
# while set1.isdisjoint(set2):
#     set2.add(num)
#     num+=1
# print(f"intersection found {set1&set2}")  
       
       #Task Manager
# tasks={
#     "study":(1,"pending"),
#     "email":(2,"done"),
#     "shop":(3,"pending")
# }  
# high_priority=["study"]
# #priorities for high ,medium, low
# priorities=(1,2,3)
# task_tags={"urgent","routine"}
# print(f"Tasks: {tasks}")
# print(f"High priority tasks: {high_priority}")
# print(f"Task priorities: {priorities}")
# print(f"Task tags: {task_tags}") 
# task="study"
# if task in tasks:
#     priority,status=tasks[task]
#     print(f"Task:{task},Priority:{priority},Status:{status}")
# else:
#     print("Task not found")
# for name in tasks.keys():
#     priority,status=tasks[name]
#     if priority == 1:
#         if name not in high_priority:
#             high_priority.append(name)
#     elif name in high_priority:
#         high_priority.remove(name)
# print(f"High priority tasks: {high_priority}")   
# if task in tasks:
#     priority,status=tasks[task]
#     if priority==priorities[0]:
#         tasks[task] = (priority, "done")
#     else:
#         print(f"No status change for {task}")
# else:   
#     print(f"No status change for { task}")   
# print(f"Updated tasks: {tasks}") 
# vowels = {'a', 'e', 'i', 'o', 'u'}   
# for char in task[:3]:
#     if char.lower() in vowels:
#         task_tags.add(char.lower())
#     else:
#         print(f"No vowel found in {char}")
# print(f"Task tags after processing: {task_tags}")       
        
# purchased_item=["apple","banana","apple","milk","banana","apple"]           
# item_count={}       
# for item in purchased_item:
#     if item in item_count:
#         item_count[item]+=1
#     else:
#         item_count[item]=1
# print("Quantities of each item")
# for item,count in item_count.items():
#     print(f"{item} : {count}")
# prices={
#     "apple":50,
#     "banana":40,
#     "milk":30
# }   
# #calculate bills
# total_bill=0
# print("Billing Details:")
# for item,count in item_count.items():
#     if item in prices:
#         item_total=prices[item]*count
#         total_bill+=item_total
#         print(f"{item}: {count} x {prices[item]}={item_total}")
#     else:
#         print(f"No price found for {item}")
# print(f"Total Bill: {total_bill}")  
# #add new prices
# new_prices=int(input(f"enter the price for {item}:"))
# prices[item]=new_prices
# item_total=count*new_prices
# total_bill+=item_total
# print(f"{item}:{count} x {prices[item]}={item_total}")
        
# students = ["Ali", "Sara", "Zain"]
# scores = [85, 92, 76]
# attendance = ["P", "A", "P"]
# present_count=0

# for name, score,att in zip(students, scores, attendance):
#     if score >= 90:
#         grade = "A"
#     elif score >= 80:
#         grade = "B"
#     elif score >= 70:
#         grade = "C"
#     else:
#         grade = "F"
        
#     if att=="P":
#             present_count+=1
#     print(f"{name}  got grade {grade}")
# print(f" present student today {present_count} out of {len(students)}")


'''parcels = ["1234", "DAMAGED", "7890", "5678", "DAMAGED"]
for parcel in parcels:
    if parcel=="DAMAGED":
        print(f"Skipped damaged parcel")
        continue
    else:
        print(f"scanned parcel {parcel}")'''
        
# users = {"admin": "1234", "user1": "abcd", "guest": "0000"}
# username=input("enter your username:")
# password=input("enter your password:")
# if username in users and users[username]==password:
#         print("login successful")
# else:
#         print("invalid username or password")

# paragraph = "python is great and python is easy to learn"
# words=paragraph.split()
# unique_words=set(words)
# print(f"unique words: {unique_words}")
# print("number of unique words",len(unique_words))
# students = ["Ali", "Sara", "Zain"]
# scores = [85, 92, 76]
# attendance = ["P", "A", "P"]  # P = Present, A = Absent

# grades = {}
# present_count = 0

# for i in range(len(students)):
#     name = students[i]
#     score = scores[i]
#     att = attendance[i]
    
#     # Grade Assignment
#     if score >= 90:
#         grade = "A"         
#     elif score >= 80:
#         grade = "B"
#     elif score >= 70:
#         grade = "C"
#     else:
#         grade = "F"
#     grades[name] = grade

#     # Attendance Count
#     if att == "P":
#         present_count += 1

# # Final Report
# print("\nStudent Grades:")
# print(grades)
# for name, grade in grades.items():
#     print(f"{name} got grade {grade}")
# print(f"\nStudents present today: {present_count} out of {len(students)}")

#                smart hotel managment system
# guests = ["Ali", "Sara", "Zain", "Fatima", "Ahmed"]
# stay_durations = [3, 2, 5, 1, 4]
# available_rooms = [101, 102, 103, 104, 105]
# room_assignments = {}   # key = guest name, value = room number
# vip_guest="Fatima"
# for name,days in zip(guests,stay_durations):
#     if name in room_assignments:
#         print(f"room already assigned to {name}")
#         continue
#     if available_rooms:
#         assingn_room=available_rooms.pop(0)
#         room_assignments[name]=assingn_room
#     else:
#         room_assignments[name]="No room available"  
# print("Room Assignment:")  
# for name,days in zip(guests,stay_durations):
#     room=room_assignments[name]
#     if name==vip_guest:
#         print("🎇Special welcome to VIP guest Fatima!")
#     print(f"{name} is assigned to room {room} for {days} days")  
    
#     if days<=2:
#         print(f"{name} Checking out soon") 
#     else:
#         print(f"{name} Enjoy your stay!")
# print(f"Total guest:{len(guests)}")      
# print(f"available room {available_rooms}")  


# Student analytical system
# students = ["Ali", "Sara", "Zain", "Fatima", "Ahmed"]
# scores = [88, 95, 66, 72, 40]
# attendance = ["P", "A", "P", "P", "A"]  # P = Present, A = Absent
# new_name=input("Enter your name:")
# new_grade=int(input("Enter your score:"))
# new_attendence=input("Present (P) or Absent (A)? ")
# students.append(new_name)
# scores.append(new_grade)
# attendance.append(new_attendence)
# grades={}
# passed=0
# failed=0
# presnt_count=0
# absent_count=0
# for name,score,att in zip(students,scores,attendance):
#     if score >90:
#         grade="A"
#     elif score>80:
#         grade="B"
#     elif score>70:
#         grade="C"
#     elif score>60:
#         grade="D"
#     else:
#         grade="Failed"
#     grades[name]=grade
#     if att=="P":
#         presnt_count+=1
#     else:
#         absent_count+=1
#     if score<60:
#         failed+=1
#     else:
#         passed+=1
# for name,grade in grades.items():
#     print(f"{name} got grade {grade}")
# print(f"Total present student:{presnt_count}")
# print(f"Total absent student:{absent_count}")
# print(f"Total psss student :{passed}")
# print(f"Total failed student:{failed}")

                            # Bank Account Manager
'''correct_pin="1234"
attempt=0
max_attempt=3
acess_granted=False
while attempt<max_attempt:
    entered_pin=input("Enter your pin:")
    if entered_pin==correct_pin:
        acess_granted=True
        break
    else:
        attempt+=1
        print(f"Incorrect PIN.Attempt left:{max_attempt-attempt}")
if not acess_granted:
    print(f"Account is block due to many attempt.")  
else:
    balance=1000
    while True:
        print(f"Welcome to the Aziz Bank:")
        print(f"1.Check balance.")
        print(f"2.Deposit Money")
        print(f"3.Withdraw money.")
        print(f"4.Exit")
        choice=input("Enter your choice(1-4):")
        if choice=="1":
            print(f"Your current balance is: {balance}")
        elif choice=="2":
            amount=int(input("Enter your amount to deposit:"))
            if amount>0:
              balance+=amount
              print(f"Deposit Rs.{amount}.New balance is: {balance}")
            else:
                print("Invalid amount to deposit.")
        elif choice=="3":
            amount=int(input("Enter your amount to withdraw:"))
            if amount<=balance:
                balance-=amount
                print(f"Withdraw Rs.{amount},Remaining balance is: {balance}")
            else:
                print("Insufficient balance.")
        elif choice=="4":
            print(f"Thank you for using the Aziz Bank.")
            break
        else:
            print("Invalid choice. Please choose a valid option(1-4).")
            '''
        
products = {
    "apple": 30,
    "banana": 10,
    "milk": 50,
    "bread": 40,
    "eggs": 100
}
cart={}
print("Available Product")
for product,price in products.items():
    print(f"{product.title():<10}➡ Rs.{price}")
while True:
    item=input(f"\nWhat would you want to buy?(or type 'done'to finish):").lower() 
    if item=="done":
        break
    if item in products:
        qty=int(input(f"How many {item} would you like to buy?"))
        if item in cart:
            cart[item]+=qty
        else:
            cart[item]=qty
        print(f"Added {qty} {item}(s) to your cart.")
    else:
        print(f"Sorry, we don't have {item}.")
    
print(f"Your shopping Cart:")
total=0
for item ,qty in cart.items():
    price=products[item]
    sub_total=price*qty
    total+=sub_total
    print(f"{item} : {qty} x {price} ➡ Rs.{price*qty}")
if total>500:
    total*=0.90
    print(f"10% is discount applied")
print(f"Total: Rs.{total}")
print("👋 Thank you for shopping at Aziz Store!")
    
    
        
    
            
    
    

          
        