# import string
# import random
# import getpass
# def check_password_strength(password):
#     issues=[]
#     if len(password)<8:
#         issues.append("Too short (minimum 8 characters)")
#     if not any(c.islower() for c in password):
#         issues.append("Missing lower case letter")
#     if not any(c.isupper() for c in password):
#         issues.append("Missing upper case letter")
#     if not any(c.isdigit() for c in password):
#          issues.append("Missing a digit")
#     if not any(c in string.punctuation for c in password):
#           issues.append("Missing a special character")
#     return issues

# def generate_password(length=12):
#      chars=string.ascii_lowercase+string.ascii_uppercase+string.punctuation+string.digits

#      return "".join(random.choice(chars) for _ in  range(length))

# password=getpass.getpass("Enter the password:")
# issues=check_password_strength(password)

# if not issues:
#      print("Strong password! you are good to go")
# else:
#      print("You got weak password")
#      for issue in issues:
#              print(f"- {issue}")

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
import string
import random
from getpass import getpass
def check_password_strength(password):
    issues=[]
    if len(password)<8:
        issues.append("Too short (minimum 8 characters)")
    if not any(c.islower() for c in password):
        issues.append("Missing lower case letter")
    if not any(c.upper()  for c in password):
        issues.append("Missing upper case letter")
    if not any(c.isdigit() for c in password):
         issues.append("Missing a digit")
    if not any(c in string.punctuation for c in password):
        issues.append("Missing a special character")
    return issues

def generate_password(length=12):
    chars=string.ascii_lowercase+string.ascii_uppercase+string.punctuation+string.digits
    return "".join(random.choice(chars) for _ in range(length))

password=getpass("Enter the password:")
issues=check_password_strength(password)
if not issues:
    print("Strong password! you are good to go")
else:
    print("You got weak password")
    for issue in issues:
        print(f"- {issue}")

user_suggestion=input("Do you need password suggestion(y/n)").lower().strip()
if user_suggestion=="y":
    try:
        length=int(input("Enter the length for password: "))
        if length <8:
            print("Length must be at least 8.")
        else:
            suggestion=generate_password(length)
            print(f"Your generated password ({length} chars): {suggestion}")
    except ValueError:
        print("Please enter a valid number.")


     
    

  
     


