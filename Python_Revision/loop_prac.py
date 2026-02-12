#Question 1
# user = int(input("Enter the number: "))
# divisors = []

# for i in range(1, user + 1):
#     if user % i == 0:
#         divisors.append(str(i))
# print(f"{user} factor is: {",".join(divisors)}")
#Question 2
# user=input("Enter the string:")
# reverse_str=" "
# for i in range(len(user)-1,-1,-1):
#     reverse_str+=user[i]
# print("Reversed string is: ",reverse_str)

#Question 3
# cart = [
#     {"item": "Laptop", "price": 1000, "quantity": 1},
#     {"item": "Mouse", "price": 25, "quantity": 2},
#     {"item": "Keyboard", "price": 75, "quantity": 1},
#     {"item": "Monitor", "price": 300, "quantity": 2}
# ]
# total=0
# for product in cart:
#     item=product['item']
#     price=product['price']
#     qty=product['quantity']
#     subtotal=price*qty
#     print(f"{item}:${price} ({qty} x {price})")
#     total += subtotal
# print("subTotal :",total)
# discount=0
# if total > 1000:
#     discount=subtotal*0.10
#     print("Discount (10%):", discount)
# final_total = total - discount
# print("Final Total:", final_total)

#Question 4
# upper_count=0
# lower_count=0
# digit_count=0
# space_count=0
# special_count=0
# user=input("enter the anything...")
# for ch in user:
#    if ch.isupper():
#        upper_count+=1
#    elif ch.islower():
#        lower_count+=1
#    elif ch.isdigit():
#        digit_count+=1
#    elif ch.isspace():
#        space_count+=1
#    else:
#        special_count+=1
# print("Uppercase:",upper_count)
# print("Lowercase:",lower_count)
# print("Digits:",digit_count)
# print("Spaces:",space_count)
# print("Special characters:",special_count)
       
#Question 5
# for i in range(1,6):
#     for j in range(i):
#         print(i,end=" ")
#     print()
# print("--------------")
# for i in range(5,0,-1):
#     for j in range(i):
#         print(j+1,end=" ")
#     print()
   
#Question 6:
# user=input("Enter the sentence:")
# word=user.split()
# longest=""
# for words in word:
#     if len(words)> len(longest):
#         longest=words
# print(f"{longest},({len(longest)} letters)")
   
#Question 7
# grades = [85, 92, 78, 95, 88, 76, 90, 82, 88, 94]
# highest_grade=max(grades)
# print("Highest Grade: ",highest_grade)
# lowest_grade=min(grades)
# average_grade=sum(grades)/len(grades)
# print("Lowest Grade: ",lowest_grade)
# print("Average Grade",average_grade)
# grade_A=0
# grade_B=0
# grade_C=0
# grade_F=0
# for grade in grades:
#     if grade >= 90:
#         grade_A+=1
#     elif grade >= 80:
#         grade_B+=1
#     elif grade >= 70:
#         grade_C+=1
#     else:
#         grade_F+=1

# print("90 above :",grade_A)
# print("80 above :",grade_B)
# print("70 above :",grade_C)
# print("Below 70 :",grade_F)  
        
 #Question 8
# list1 = [1, 2, 3, 4, 5, 6, 7, 8]
# list2 = [5, 6, 7, 8, 9, 10, 11, 12]
# new_list=[]
# for number in list1:
#     if number in list2:
#         new_list.append(number)     
    
# print("common element:",new_list) 

#Question 9
# for i in range(1, 6):
#     spaces = 5- i
#     stars = 2*i - 1
#     print(" " * spaces + "*" * stars)

# for i in range(1,6) :
#     spaces=5-i
#     stars=2*i-1
#     print(" "*spaces +"*"*stars)
# for j in range(4,0,-1):
#     spaces=5-j
#     stars=2*j-1
#     print(" "*spaces +"*"*stars)
#Questiion 10

# user=input("Enter the password at least 8 characters:")
# length_pass=len(user)
# specials = "!@#$%^&*"
# isupper=False
# islower=False
# isdigit=False
# isspecial=False

# for ch in user:
#     if ch.isupper():
#         isupper=True
#     elif ch.islower():
#         islower=True
#     elif ch.isdigit():
#         isdigit=True
#     elif ch in specials:
#         isspecial=True
        
        
# if isupper:
#     print("Uppercase: Yes")
# else:
#     print("Uppercase: No")
# if islower:
#     print("Lowercase: Yes")
# else:
#     print("Lowercase: No")
# if isdigit:
#     print("Digit: Yes")
# else:
#     print("Digit: No")
# if isspecial:
#     print("Special character: Yes")
# else:
#     print("Special character: No")
    
# score=0
# if length_pass >= 8:
#     score += 1
# if isupper:
#     score += 1
# if islower:
#     score += 1
# if isdigit:
#     score += 1
# if isspecial:
#     score += 1
# if score ==5:
#     print("Strong Password.")
# elif score >=3:
#     print("Medium Password.")
# else:
#     print("Weak Password.")

# user=int(input("Enter the number:"))
# str_num=str(user)
# total=0
# for d in str_num:
#     digit=int(d)
#     total+=digit**3
# if total==user:
#     print(f"The number {user} is Armstrong.")
# else:
#     print(f"The number {user} is not Armstrong.")

#Question 12

# for student in range(1,6):
#     present = 0
#     print(f"\nStudent {student}:")
#     for day in range(1,8):
#         attendence=input(f"Day {day} (P/A): ").lower()
        
#         if attendence=="p":
#             present+=1
            
#     percentage=(present/7)*100
#     print(f"Attendance: {percentage:.2f}%")
#     if percentage < 75:
#         print("Warning: Low attendance!")
        
# for i in range(1, 6):
#     spaces = 5- i
#     stars = 2*i - 1
#     print(" " * spaces + "*" * stars)

# for i in range(1,6) :
#     spaces=5-i
#     stars=2*i-1
#     print(" "*spaces +"*"*stars)
# for j in range(4,0,-1):
#     spaces=5-j
#     stars=2*j-1
#     print(" "*spaces +"*"*stars)

        
        
    