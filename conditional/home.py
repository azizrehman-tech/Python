# print("*"*50)
# print("Welcome to the Cafetaria System")
# print("*"*50)
# print("\nSelect the option:")

# while True:

#     order={
#         "1":"Milk Tea",
#         "2":"Black Tea",
#         "3":"coffee",
#         "4":"Capasium Coffee",
#         "5":"lattee coffee",
#         "6":"Green Tea",
#         "7":"Exit"
#     }

#     for i,j in order.items():
#         print(i,".",j)
#     print("*"*50)

#     select_item=input("Select the items(1-5):")
#     match select_item:
        
#         case "1":
#             print("You select", order[select_item])
#         case "2":
#             print("You select", order[select_item])
#         case "3":
#             print("You select", order[select_item])
#         case "4":
#             print("You select", order[select_item])
#         case "5":
#             print("You select", order[select_item])
#         case "6":
#             print("You select", order[select_item])
#         case "7":
#             print("Exit the Program. ")
#             print("Thank you for coming")
#             break
#         case _:
#             print("Invalid Option.Select (1-7):")

#     print("*"*50)

#     add_items=input("Do you want to enter more items(yes/No):").lower()
#     if add_items=="yes":
#         continue
#     elif add_items=="no":
#         print("Exit the Program. ")
#         break
#     else:
#         print("Invalid option.")
    
# print("*"*50)
# print("User interface System")
# print("*"*50)
# name=input("Enter your name:")
# email=input("Enter your email:")
# password=input("Enter your password:")
# skill=input("Enter your skills:")
# education=input("Enter your education:")
# phone=input("Enter your phone number:")
# print("*"*50)
# user_input={

#     "Name":name,
#     "Email":email,
#     "Password":password,
#     "Skill":skill,
#     "Education":education,
#     "Phone Number":phone
# }

# for i,j in user_input.items():
#     print(i,":",j)
# print("*"*50)

# from datetime import date
# print("---Age Calculator---")

# def cal_age(birth_year,birth_mon,birth_day):
#     today=date.today()
#     birth_date=date(birth_year,birth_mon,birth_day)

#     age_year=today.year-birth_date.year
#     age_month=today.month-birth_date.month
#     age_day=today.day-birth_date.day

#     if age_day<0:
#         age_month-=1
#         age_day+=30
#     if age_month<0:
#         age_year-=1
#         age_month+12
#     return age_year,age_month,age_day

# year=int(input("Enter your age:"))
# month=int(input("Enter the month: "))
# day=int(input("Enter the day:"))

# year,month,day=cal_age(year,month,day)
# print("\n Your age:")
# print(f"Year:{year} | Month:{month} | Day:{day}")

# class login:
#     def __init__(self,username,password):
#         self.username=username
#         self.password=password
    
#     def check(self,u,p):
#         if self.username==u and self.password==p:
#             print("Login Successful")
#         else:
#             print("Invalid Credentials")

# User=login("Admin","1234")
# username=input("Enter the Username:")
# password=input("Enter the Password:")
# User.check(username,password)

# Rent Calculator
# print("----- Rent calculator-----")
# rent=int(input("Enter the total of hostel/flat: "))
# food=int(input("Enter the total amount spend on food: "))
# electricity=int(input("Enter the total electricity bills: "))
# charge=int(input("Enter the amount per unit: "))
# person=int(input("Enter the total Person: "))

# electricity_amount=electricity*charge
# shared_bills=float(rent+food+electricity_amount)
# per_person=float(shared_bills/person)

# print("\n-----Summary-----")
# print(f"---total bills :{shared_bills: .2f}")
# print(f"---Bill per person:{per_person: .2f}")


# OOP version of Task manager

# import os 
# class TaskManger:
#     TASK_FILE = "tasks.txt"
  
    
#     def __init(self):
#         self.tasks=[]
#         self.load_tasks()
    
#     def load_tasks(self):
#         try:
#             if os.path.exists(self.TASK_FILE):
#                 with open(self.TASK_FILE,"r",encoding="utf-8") as f:
#                     for line in f:
#                         if not line.strip():
#                             continue
#                         text,status=line.strip().rsplit("||",1)
#                         self.tasks.append({"text":text,"status":status=="done"})
#         except Exception as e:
#             print(f"Error loading tasks: {e}")
    
#     def save_tasks(self):
#         try:
#             with open(self.TASK_FILE,"w",encoding="utf-8") as f:
#                 for task in self.tasks:
#                     status="done" if task["status"] else "pending"
#                     f.write(f"{task['text']} ||{status}\n")
#         except Exception as e:
#             print(f"Error saving tasks: {e}")

#     def add_task(self):
#         text_task=input("Enter the task description:")
#         self.tasks.append({"text":text_task,"status":False})
#         self.save_tasks()
#         print("Task added successfully.")

#     def view_tasks(self):
#         if not self.tasks:
#             print("No tasks available.")
#             return
#         for idx,task in enumerate(self.tasks,1):
#             status="done" if task["status"] else "pending"
#             print(f"{idx}. {task['text']} - {status}")
    
#     def mark_task_done(self):
#         self.view_tasks()
#         try:
#             task_num=int(input("Enter the task number to mark as done:"))
#             if 1<=task_num<=len(self.tasks):
#                 self.tasks[task_num-1]["status"]=True
#                 self.save_tasks()
#                 print("Task marked as done.")
#             else:
#                 print("Invalid task number.")
#         except ValueError:
#             print("Please enter a valid number.")
    
#     def delete_task(self):
#         self.view_tasks()
#         try:
#             task_num=int(input("Enter the task number to delete:"))
#             if 1<=task_num<=len(self.tasks):
#                 del self.tasks[task_num-1]
#                 self.save_tasks()
#                 print("Task deleted successfully.")
#             else:
#                 print("Invalid task number.")
#         except ValueError:
#             print("Please enter a valid number.")
#     def run(self):
#         while True:
#             print("\n--- Task Manager ---")
#             print("1. Add Task")
#             print("2. View Tasks")
#             print("3. Mark Task as Done")
#             print("4. Delete Task")
#             print("5. Exit")
#             choice=input("Select an option (1-5):")
#             match choice:
#                 case "1":
#                     self.add_task()
#                 case "2":
#                     self.view_tasks()
#                 case "3":
#                     self.mark_task_done()
#                 case "4":
#                     self.delete_task()
#                 case "5":
#                     print("Exiting Task Manager.")
#                     break
#                 case _:
#                     print("Invalid option. Please select between 1-5.")

# if __name__=="__main__":
#     task_manager=TaskManger()
#     aziz=TaskManger()
#     aziz.run()
#     task_manager.run()


# import random
# import string
# from getpass import getpass

# def check_password(password):
#     issuse=[]
#     if len(password)<8:
#         issuse.append("Length should be at least 8 characters.")
#     if not any(c.isupper()  for c in password):
#         issuse.append("Missing upper case letter")
#     if not any(c.islower() for c in password):
#         issuse.append("Missing lower case letter")
#     if not any(c.isdigit() for c in password):
#          issuse.append("Missing a digit")
#     if not any(c in string.punctuation for c in password):
#         issuse.append("Missing a special character")
#     return issuse

# def generate_password(length=12):
#     chars=string.ascii_lowercase+string.ascii_uppercase+string.punctuation+string.digits
#     return "".join(random.choice(chars) for _ in range(length))

# password=getpass("Enter the password:")
# issues=check_password(password)
# if not issues:
#     print("Strong password! you are good to go")
# else:
#     print("You got weak password")
#     for issue in issues:
#         print(f"- {issue}")
# user_suggestion=input("Do you need password suggestion(y/n)").lower().strip()
# if user_suggestion == "y":
#     try:
#         length = int(input("Enter the length for password: "))
#         if length < 8:
#             print("Length must be at least 8.")
#         else:
#             suggestion = generate_password(length)
#             print(f"Your generated password ({length} chars): {suggestion}")
#     except ValueError:
#         print("Please enter a valid number.")

# import os 
# import csv
# FILENAME="contacts.csv"

# if not os.path.exists(FILENAME):
#     with open(FILENAME,"w",newline="",encoding="utf-8") as f:
#         writer=csv.writer(f)
#         writer.writerow(["Name", "Phone", "Email"])

# def add_contact():
#     name=input("Enter the name: ").strip()
#     phone=input("Enter the phone number: ").strip()
#     email=input("Enter the email: ").strip()

#     with open(FILENAME,"r",encoding="utf-8") as f:
#         reader=csv.DictReader(f)
#         for row in reader:
#             if row['Name'].lower()==name.lower():
#                 print(f"{name} Contact name already exit")
#                 return
    

#     with open(FILENAME,"a",newline="",encoding="utf-8")as f:
#         writer=csv.writer(f)
#         writer.writerow([name,phone,email])
#         print("Added Succesfully...")
    
# def view_contacts():
#     with open(FILENAME,"r",encoding="utf-8") as f:
#         reader=csv.DictReader(f)
#         contacts=list(reader)
#         if not contacts:
#             print("📭 No contacts")
#             return
#         print("\n📇 Your Contacts:\n")
#         for i,contact in enumerate(contacts,1):
#             print(f"{i}. {contact['Name']} | 📞 {contact['Phone']} | ✉️  {contact['Email']}")

# def search_contact():
#     name=input("Enter the name for search: ").strip()
#     found=False
#     with open(FILENAME,"r",encoding="utf-8") as f:
#         reader=csv.DictReader(f)
#         for row in reader:
#             if row['Name'].lower()==name.lower():
#                 print("Name: ",row['Name'], "|", " 📞", row['Phone'])
#                 found=True
#             if not found:
#                 print("No matching found...")

# def main():
#     while True:
#         print("\n📒 Contact Book")
#         print("1. Add Contact")
#         print("2. View All Contacts")
#         print("3. Search Contact")
#         print("4. Exit")
#         choice=input("Enter the choice (1-4):").strip()
#         match choice:
#             case "1":
#                 add_contact()
#             case "2":
#                 view_contacts()
#             case "3":
#                 search_contact()
#             case "4":
#                 print("Thank you for using our software")
#                 break
#             case _:
#                 print("Enter the valid number (1-4).")
    
# if __name__=="__main__":
#     main()
    

#OOP version

# import os
# import csv

# class ContactBook:
#     fileName="contacts.csv"

#     def __init__(self):
#         self.initialize_file()
    
#     def initialize_file(self):
#         if not os.path.exists(self.fileName):
#             with open(self.fileName,"w",newline="",encoding="utf-8") as f:
#                 writer=csv.writer(f)
#                 writer.writerow(["Name", "Phone", "Email"])
    
#     def add_contact(self):
#         name=input("Enter the name: ").strip()
#         phone=input("Enter the phone:" ).strip()
#         email=input("Enter the Email: ").strip()

#         with open(self.fileName,"r",encoding="utf-8") as f:
#             reader=csv.DictReader(f)
#             for row in reader:
#                 if row['Name'].lower()==name.lower():
#                     print(f"❌ {row['Name']} already exits...")
#                     return 
                
#         with open(self.fileName,"a",newline="",encoding="utf-8") as f:
#             writer=csv.writer(f)
#             writer.writerow([name,phone,email])
#             print("Added Successfully----")
    
#     def view_contact(self):
#         with open(self.fileName,"r",encoding="utf-8") as f:
#             reader=csv.DictReader(f)
#             contacts=list(reader)
#         if not contacts:
#             print("📭 No contacts found.")
#             return
        
#         print("\n📇 Contact List:\n")
#         for i, c in enumerate(contacts, 1):
#             print(f"{i}. {c['Name']} | 📞 {c['Phone']} | ✉️ {c['Email']}")

#     def search_contact(self):
#         name = input("Enter name to search: ").strip()
#         found = False

#         with open(self.FILENAME, "r", encoding="utf-8") as f:
#             reader = csv.DictReader(f)
#             for row in reader:
#                 if row["Name"].lower() == name.lower():
#                     print(f"✅ {row['Name']} | 📞 {row['Phone']} | ✉️ {row['Email']}")
#                     found = True
#                     break

#         if not found:
#             print("❌ No matching contact found.")

#     def run(self):
#         while True:
#             print("\n📒 Contact Book")
#             print("1. Add Contact")
#             print("2. View Contacts")
#             print("3. Search Contact")
#             print("4. Exit")

#             choice = input("Choose (1-4): ").strip()

#             match choice:
#                 case "1":
#                     self.add_contact()
#                 case "2":
#                     self.view_contacts()
#                 case "3":
#                     self.search_contact()
#                 case "4":
#                     print("👋 Goodbye!")
#                     break
#                 case _:
#                     print("⚠ Invalid option")

# if __name__=="__main__":
#     app=ContactBook()
#     app.run()


# def collect_data():
#     students={}
#     while True:
#         name=input("Enter the name or done to exit: ").strip()
#         if name.lower()=="done":
#             break
#         if name in students:
#             print(f"{name} already exits")
#             continue
#         try:
#             marks=float(input(f"Enter the marks for {name}: "))
#             students[name]=marks
#         except ValueError:
#             print("Enter the valid number for marks...")

#     return students

# def display_reports(students):
#     if not students:
#         print("No student found ❌")
#         return 
    
#     marks=list(students.values())
#     max_score=max(marks)
#     min_score=min(marks)
#     avg=sum(marks)/len(marks)

#     topper=[name for name,score in students.items() if score==max_score]
#     bottomer=[name for name,score in students.items() if score==min_score]

#     print("\n📃 Students Report:\n")
#     print("-"*30)
#     print("Total Students :",len(students))
#     print(f"Highest Marks : {max_score} by {', '.join(topper)}")
#     print(f"Lowest Marks : {min_score} by {', '.join(bottomer)}")
#     print("-"*30)

#     print("Detailed Marks 🗓️")
#     for name, score in students.items():
#         print(f" - {name}: {score}")

# students=collect_data()
# display_reports(students)

# OOP version 
# import os
# import csv
# FILENMAE="students.csv"
# class StudentManager:
#     def __init__(self,filename):
#         self.filename=filename
#         self.students={}
#         self.load_students()
    
#     def load_students(self):
#         if not os.path.exists(self.filename):
#             with open(self.filename,"w",newline="",encoding="utf-8") as f:
#                 writer=csv.writer(f)
#                 writer.writerow(["Name","Marks","Grade"])
#                 return
            
#         with open(self.filename,"r",encoding="utf-8") as f:
#             reader=csv.DictReader(f)
#             for row in reader:
#                 self.students[row["Name"]]=float(row["Marks"])

#     def save_students(self):
#         with open(self.filename,"w",newline="",encoding="utf-8") as f:
#             writer=csv.writer(f)
#             writer.writerow(["Name","Marks","Grade"])
#             for name,marks in self.students.items():
#                 writer.writerow([name,marks,self.get_grade(marks)])
    
#     def get_grade(self,marks):
#         if marks>=90:
#             return "A"
#         elif marks>=80:
#             return "B"
#         elif marks>=70:
#             return "C"
#         elif marks>=60:
#             return "D"
#         else:
#             return "Fail"
    
#     def add_studuent(self):
#         name=input("Enter the student name: ").strip()
#         if name in self.students:
#             print(f"{name} already exits")
#             return
#         try:
#             marks=float(input(f"Enter the marks for {name}: "))
#             self.students[name]=marks
#             self.save_students()
#             print("Student added successfully.")
#         except ValueError:
#             print("Enter the valid number for marks...")

#     def display_reports(self):
#         if not self.students:
#             print("No student data ❌")
#             return
#         marks=list(self.students.values())
#         print("\n📃 Students Report:\n")
#         print("-"*30)
#         print("Total Students :",len(self.students))
#         print(f"Highest Marks : {max(marks)}")
#         print(f"Lowest Marks : {min(marks)}")
#         print("-"*30)

#         print("Detailed Marks 🗓️")
#         for name, score in self.students.items():
#             print(f" - {name}: {score} | Grade: {self.get_grade(score)}")
#     def search_student(self):
#         name=input("Enter the student name to search: ").strip()
#         found=False
#         if name in self.students:
#             print(f"✅ {name} | Marks: {self.students[name]} | Grade: {self.get_grade(self.students[name])}")
#             found=True
#         if not found:
#             print("❌ No matching student found.")
    
#     def update_student(self):
#         name=input("Enter the student name to update: ").strip()
#         if name not in self.students:
#             print(f"{name} does not exist.")
#             return
#         try:
#             marks=float(input(f"Enter the new marks for {name}: "))
#             self.students[name]=marks
#             self.save_students()
#             print("Student marks updated successfully.")
#         except ValueError:
#             print("Enter the valid number for marks...")

#     def run(self):
#         while True:
#             print("\n--- Student Manager ---")
#             print("1. Add Student")
#             print("2. View Reports")
#             print("3. Search Student")
#             print("4. Update Student Marks")
#             print("5. Exit")
#             choice=input("Select an option (1-5):").strip()
#             match choice:
#                 case "1":
#                     self.add_studuent()
#                 case "2":
#                     self.display_reports()
#                 case "3":
#                     self.search_student()
#                 case "4":
#                     self.update_student()
#                 case "5":
#                     print("Exiting Student Manager.")
#                     break
#                 case _:
#                     print("Invalid option. Please select between 1-5.")
           
# if __name__=="__main__":
#     manager=StudentManager(FILENMAE)
#     manager.run()


# Working with json file
import json
data = {
    "name": "Yuri",
    "skills": ["Python", "AI", "C++"]
}

# with open("aziz.json","w",encoding="utf-8") as f:
#     json_data=json.dump(data,f,indent=4)

# with open("aziz.json","r",encoding="utf-8") as f:
#     load_data=json.load(f)
#     print(load_data)
#     print(type(load_data))
#load
#update
#Save
# # with open("aziz.json","r",encoding="utf-8") as f:
# #     data=json.load(f)
# # data["name"]="Aziz"
# # data["skills"].append("Data science")
# # with open("aziz.json","w",encoding="utf-8") as f:
# #     json.dump(data,f,indent=4)

# # data_ad={
# #     "user":{
# #         "name":"Aziz",
# #         "age":18,
# #         "education":{
# #             "degree":"AI",
# #             "year":2025
# #         }
# #     }
# # }
# # aziz=data_ad["user"]["education"]["degree"]
# # print(aziz)
# # for i,j in data_ad.items():
# #     print(i,j)
# # info={
# #     "name":"Aziz",
# #     "age":20,
# #     "skills":["Python","AI","C++","Data Science"]
# # }
# # with open("practice.json","w",encoding="utf-8") as f:
# #     json.dump(info,f,indent=4)
# #     print("Data save successfully---")
    
# # with open("practice.json","r",encoding="utf-8") as f:
# #     data_load=json.load(f)
# # data_load["age"]=24
# # # data_load["hobby"]=["Playing cricket","Reading","Nature expoloring"]
# # data_load.setdefault("hobby",[]).extend(["Playing cricket","Reading","Nature expoloring"])
# # with open("practice.json","w",encoding="utf-8") as f:
# #     json.dump(data_load,f,indent=4)
# #     print("Data save successfully---")
# import os
# import json
# filename="advance.json"
# def load():
#     if os.path.exists(filename):
#         with open(filename,"r",encoding="utf-8") as f:
#            return json.load(f)

# def save_user(user):
#     with open(filename,"w",encoding="utf-8") as f:
#         json.dump(user,f,indent=4)

# def add_user(users):
#     name = input("Enter name: ")
#     age = input("Enter age: ")

#     user={
#         "name":name,
#         "age":age
#     }

#     users.append(user)
#     save_user(users)
#     print("✅ User added successfully!")

# def view_users(users):
#     if not users:
#         print("❌ No user found")
#         return
#     print("\n ---Users List---")
#     for i,user in enumerate(users,1):
#         print(f"{i}. Name:{user['name']}, Age:{user['age']}")

# def main():
#  users=load()
#  while True:
#     print("\n==== MENU ====")
#     print("1. Add User")
#     print("2. View Users")
#     print("3. Exit")

#     choice = input("Enter your choice: ")
#     if choice == "1":
#             add_user(users)
#     elif choice == "2":
#         view_users(users)
#     elif choice == "3":
#         print("👋 Exiting program. Bye!")
#         break
#     else:
#         print("❌ Invalid choice. Try again.")

# main()
     










# import os
# import json
# FILENAME="movies.json"

# def load_movies():
#     if not os.path.exists(FILENAME):
#         return []
#     with open(FILENAME,"r",encoding="utf-8") as f:
#         return json.load(f)
    
# def save_movies(movies):
#     with open(FILENAME,"w",encoding="utf-8") as f:
#         json.dump(movies,f,indent=2)

# def add_movies(movies):
#     title=input("Enter the movie name: ").strip().lower()
#     if any(movies['title'].lower()==title for movie in movies):
#         print("Movie already exits")
#         return
#     genre=input("Genre: ").strip().lower()
#     try:
#         rating=float(input("Enter rating(0-10):"))
#         if not(0 <=rating <=10):
#             raise ValueError
#     except ValueError:
#         print("Please enter valid number..")
#         return
#     movies.append({"title":title, "genre":genre, "rating":rating})
#     save_movies(movies)
#     print("Movies Added ✔")

# def search_movies(movies):
#     term=input("Enter the title or genre: ").strip().lower()
#     results=[movie for movie in movies if term in movie['title'].lower() or term in movie['genre']]
#     if not results:
#         print("No matching result")
#         return
#     print(f" Found {len(results)} result(s)")

#     for movie in results:
#         print(f"{movie['title']} -- {movie['genre']} -- {movie['rating']}")

# def view_movies(movies):
#     if not movies:
#         print("No movies in DB")
#         return
    
#     for movie in movies:
#         print(f"{movie['title']} -- {movie['genre']} -- {movie['rating']}")
#     print("-"*30)

# def run_movie_db():
#     movies=load_movies()

#     while True:
#         print("\n🍿 MyMovieDB")
#         print("1. Add Movie")
#         print("2. Search Movie")
#         print("3. View All Movies")
#         print("4. Exit")

#         choice=input("Select an option(1-4):").strip()
#         match choice:
#             case "1":
#                 add_movies(movies)
#             case "2":
#                 search_movies(movies)
#             case "3":
#                 view_movies(movies)
#             case "4":
#                 print("Thank you for using MyMovieDB")
#                 break
#             case _:
#                 print("Invalid option. Please select (1-4).")
# if __name__ == "__main__":
#     run_movie_db()


    
                
        

    







