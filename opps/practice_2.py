class BankAccount:
    def __init__(self, acc_no, acc_holder, balance=0):
        self.acc_no = acc_no
        self.acc_holder = acc_holder
        self.__balance = balance
        
    @property
    def check_bal(self):
        return self.__balance
    
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return f"Deposited {amount}. New balance: {self.__balance}"
        else:
            return "Deposit amount must be positive."
            
    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            return f"Withdrew {amount}. New balance: {self.__balance}"
        elif amount > self.__balance:
            return "Insufficient funds."
        else:
            return "Withdrawal amount must be positive."


class SavingsAccount(BankAccount):
    def __init__(self, acc_no, acc_holder, balance=0, interest_rate=0.02):
        super().__init__(acc_no, acc_holder, balance)
        self.interest_rate = interest_rate
        
    def add_interest(self):
        interest = self.check_bal * self.interest_rate
        return self.deposit(interest)


class CheckingAccount(BankAccount):
    def __init__(self, acc_no, acc_holder, balance=0, transaction_fee=1.0):
        super().__init__(acc_no, acc_holder, balance)
        self.transaction_fee = transaction_fee

    def withdraw(self, amount):
        total = amount + self.transaction_fee
        if total > self.check_bal:
            return "Insufficient funds (including transaction fee)."
        return super().withdraw(total)


# --- Global storage for accounts ---
accounts = {}

# --- Functions for account management ---
def create_account():
    acc_no = int(input("Enter your account number: "))
    name = input("Enter your name: ")

    print("\nChoose Account Type:")
    print("1. Savings Account")
    print("2. Checking Account")
    acc_choice = input("Enter choice (1/2): ")

    if acc_choice == "1":
        account = SavingsAccount(acc_no, name, 0.0, interest_rate=0.05)
    else:
        account = CheckingAccount(acc_no, name, 0.0, transaction_fee=2.5)

    accounts[acc_no] = account
    print(f" Account created successfully for {name}!")


def select_account():
    acc_no = int(input("Enter your account number: "))
    if acc_no in accounts:
        return accounts[acc_no]
    else:
        print(" Account not found!")
        return None


# --- Main Program ---
while True:
    print("\n==== Welcome to the Bank ====")
    print("1. Create new account")
    print("2. Login to existing account")
    print("3. Exit")
    choice = int(input("Enter your choice: "))

    if choice == 1:
        create_account()

    elif choice == 2:
        account = select_account()
        if account:
            # once logged in
            while True:
                print("\n--- Bank Menu ---")
                print("1. Deposit")
                print("2. Withdraw")
                print("3. Check Balance")
                if isinstance(account, SavingsAccount):
                    print("4. Add Interest")
                print("5. Logout")

                choice = int(input("Enter your choice: "))
                match choice:
                    case 1:
                        amount = float(input("Enter the amount to deposit: "))
                        print(account.deposit(amount))
                    case 2:
                        amount = float(input("Enter the amount to withdraw: "))
                        print(account.withdraw(amount))
                    case 3:
                        print("Your balance =", account.check_bal)
                    case 4:
                        if isinstance(account, SavingsAccount):
                            print(account.add_interest())
                        else:
                            print("Interest option not available for this account.")
                    case 5:
                        print("Logging out...")
                        break
                    case _:
                        print("Invalid choice!")

    elif choice == 3:
        print("Exiting system. Goodbye!")
        break

    else:
        print("Invalid choice!")



# # ------------------------------
# # 📌 Student Class
# # ------------------------------
# class Student:
#     def __init__(self, Id, name, age):
#         self.Id = Id
#         self.name = name
#         self.age = age
#         self.courses = []

#     def enroll_course(self, course_code):
#         if course_code not in self.courses:
#             self.courses.append(course_code)
#             return f"✅ Enrolled in {course_code}"
#         return f"⚠ Already enrolled in {course_code}"

#     def drop_course(self, course_code):
#         if course_code in self.courses:
#             self.courses.remove(course_code)
#             return f"🗑 Dropped {course_code}"
#         return f"⚠ Not enrolled in {course_code}"

#     def list_courses(self):
#         return self.courses if self.courses else "No courses enrolled yet."

#     def __str__(self):
#         return f"ID: {self.Id}, Name: {self.name}, Age: {self.age}, Courses: {self.courses}"


# # ------------------------------
# # 📌 Course Class
# # ------------------------------
# class Course:
#     def __init__(self, code, name, instructor):
#         self.code = code
#         self.name = name
#         self.instructor = instructor

#     def __str__(self):
#         return f"Code: {self.code}, Name: {self.name}, Instructor: {self.instructor}"


# # ------------------------------
# # 📌 School Class (Manager)
# # ------------------------------
# class School:
#     def __init__(self):
#         self.students = []
#         self.courses = []

#     # --- Student Methods ---
#     def add_student(self, Id, name, age):
#         for s in self.students:
#             if s.Id == Id:
#                 return "⚠ Student with this ID already exists."
#         new_student = Student(Id, name, age)
#         self.students.append(new_student)
#         return f"✅ Student {name} added."

#     def remove_student(self, Id):
#         for s in self.students:
#             if s.Id == Id:
#                 self.students.remove(s)
#                 return f"🗑 Removed student {s.name}"
#         return "⚠ Student not found."

#     def get_student(self, Id):
#         for s in self.students:
#             if s.Id == Id:
#                 return s
#         return None

#     def list_students(self):
#         return self.students if self.students else "⚠ No students found."

#     # --- Course Methods ---
#     def add_course(self, code, name, instructor):
#         for c in self.courses:
#             if c.code == code:
#                 return "⚠ Course with this code already exists."
#         new_course = Course(code, name, instructor)
#         self.courses.append(new_course)
#         return f"✅ Course {name} added."

#     def list_courses(self):
#         return self.courses if self.courses else "⚠ No courses found."

#     # --- Enrollment ---
#     def enroll_student(self, student_id, course_code):
#         student = self.get_student(student_id)
#         if not student:
#             return "⚠ Student not found."

#         for c in self.courses:
#             if c.code == course_code:
#                 return student.enroll_course(course_code)
#         return "⚠ Course not found."

#     def drop_student_course(self, student_id, course_code):
#         student = self.get_student(student_id)
#         if not student:
#             return "⚠ Student not found."
#         return student.drop_course(course_code)


# # ------------------------------
# # 📌 Menu Driven System
# # ------------------------------
# def main():
#     school = School()

#     while True:
#         print("\n===== 🏫 Student Management System =====")
#         print("1. Add new student")
#         print("2. Add new course")
#         print("3. Enroll student in course")
#         print("4. Drop student from course")
#         print("5. View a student’s courses")
#         print("6. Show all students")
#         print("7. Show all courses")
#         print("8. Remove student")
#         print("9. Exit")

#         choice = input("👉 Enter your choice: ")

#         if choice == "1":
#             try:
#                 Id = int(input("Enter student ID: "))
#                 name = input("Enter student name: ")
#                 age = int(input("Enter student age: "))
#                 print(school.add_student(Id, name, age))
#             except ValueError:
#                 print("⚠ Invalid input!")

#         elif choice == "2":
#             code = input("Enter course code: ")
#             name = input("Enter course name: ")
#             instructor = input("Enter instructor name: ")
#             print(school.add_course(code, name, instructor))

#         elif choice == "3":
#             try:
#                 Id = int(input("Enter student ID: "))
#                 code = input("Enter course code: ")
#                 print(school.enroll_student(Id, code))
#             except ValueError:
#                 print("⚠ Invalid input!")

#         elif choice == "4":
#             try:
#                 Id = int(input("Enter student ID: "))
#                 code = input("Enter course code: ")
#                 print(school.drop_student_course(Id, code))
#             except ValueError:
#                 print("⚠ Invalid input!")

#         elif choice == "5":
#             try:
#                 Id = int(input("Enter student ID: "))
#                 student = school.get_student(Id)
#                 if student:
#                     print(f"📘 Courses for {student.name}: {student.list_courses()}")
#                 else:
#                     print("⚠ Student not found.")
#             except ValueError:
#                 print("⚠ Invalid input!")

#         elif choice == "6":
#             students = school.list_students()
#             if isinstance(students, list):
#                 print("\n👨‍🎓 All Students:")
#                 for s in students:
#                     print(s)
#             else:
#                 print(students)

#         elif choice == "7":
#             courses = school.list_courses()
#             if isinstance(courses, list):
#                 print("\n📚 All Courses:")
#                 for c in courses:
#                     print(c)
#             else:
#                 print(courses)

#         elif choice == "8":
#             try:
#                 Id = int(input("Enter student ID to remove: "))
#                 print(school.remove_student(Id))
#             except ValueError:
#                 print("⚠ Invalid input!")

#         elif choice == "9":
#             print("👋 Exiting system. Goodbye!")
#             break

#         else:
#             print("⚠ Invalid choice! Try again.")


# if __name__ == "__main__":
#     main()
