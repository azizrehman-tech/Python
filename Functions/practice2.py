# # Expense Tracker App
# expenses=[
#     {"amount":500,"category":"Food","note":"lunch with friends"}
# ]
# # Add a new expense
# def add_expense():
#     while True:
#         try:
#              new_amount=float(input("Enter the amount:"))
#              if new_amount<=0:
#                  print("Invalid amount. Please enter a positive number.")
#                  continue
#              break
#         except ValueError:
#              print("Invalid amount. Please enter a valid number.")
#     while True:
#         new_category=input("Enter the category:").lower()
#         if not new_category.isalpha():
#            print("Invalid category. Please enter a letter only.")
#         else:
#             break
#     new_note=input("Enter the new note:").lower()
#     expenses.append({"amount":new_amount,"category":new_category,"note":new_note})
#     print("Expense added successfully!")
# def view_expenses():
#     if not expenses:
#         print("No expenses to display!")
#         return
    #   print("\nExpenses list:")
#     for i,expense in enumerate(expenses,1):
#        
#         print(f"{i}. Amount:${expense['amount']}, Category:{expense['category']}, Note:{expense['note']}")

# def view_total():
#     if not expenses:
#         print("No expenses to display!")
#     total=0
#     for expense in expenses:
#         total += expense['amount']
#     print(f"Total expenses: ${total}")
#     # total = sum(expense['amount'] for expense in expenses)
#     # print(f"Total expenses: ${total}")
# def delete_expense():
#     if not expenses:
#         print("No expenses to delete!")
#         return
#     view_expenses()
#     try:
#         number= int(input("Enter the number of the expense to delete:"))
#         if 1<= number<=len(expenses):
#             deleted=expenses.pop(number-1)
#             print(f"Deleted:${deleted['amount']},{deleted['category']},{deleted['note']}")
#             print("Expense deleted successfully!")
#         else:
#             print("Invalid expense number!")
#     except ValueError:
#         print("Invalid input!Please enter a valid number.")
# def view_total_by_category():
#     category = input("Enter category to check total: ").lower()
#     total = sum(exp['amount'] for exp in expenses if exp['category'] == category)
#     print(f"Total spent on {category}: ${total}")
# def view_total_by_category():
#     category = input("Enter category to check total: ").lower()
#     total = 0  # Start with 0

#     for expense in expenses:
#         if expense["category"] == category:
#             total += expense["amount"]  # Add amount to total if category matches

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
#             add_expense()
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
            
    
# Contact Book App (Digital Phone Book)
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
#     new_email=input("Enter the email:")
#     if not ("@" in new_email and "." in new_email):
#         print("Invalid email! Please enter a valid email address.")
#         return
#     contacts.append({"name":new_name,"phone":new_phone,"email":new_email})
#     print("Contact added successfully!")
# # show all contacts
# def view_contacts():
#     if not contacts:
#         print("contacts not avaialble.")
#         return
#     print("📒 Your Contacts:")
#     for i,contact in enumerate(contacts,1):
#         print(f"{i}.Name:{contact['name']}, Phone:{contact['phone']}, Email:{contact['email']}")
# #Search by name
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
# #delete contact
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
# # Function to add a book to the library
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
# # Function to view all books in the library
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
# #Function for search by title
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
# #Fuction to delete a book:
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
# #Function to borrow a book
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
                    
    

            

        

        
    


        

  
        
    
    

    