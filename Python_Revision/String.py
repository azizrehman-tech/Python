# name="Aziz"
# print("Hello, " + name + "! Welcome to the Python world.")

# school="OpenAI Academy"
# college="AI University"
# full_name=school + " " + college
# print("I study at " + full_name + ".")
# print(len(full_name))

# # indexing
# print(full_name[0])  # First character
# print(full_name[5])  # Sixth character
# print(full_name[-1]) # Last character

# # Slicing
# print(full_name[0:6])   # First six characters
# print(full_name[7:])    # From eighth character to end
# split=full_name.split(" ")
# print(split)
# print(full_name.upper())
# print(full_name.lower())
# full_namee=full_name.replace("Academy", "Institute")
# print(full_namee)

# Practinig Question by Cloud
# name="Aziz"
# print(name)
# print(len(name))
# lastName="Rehman"
# full_name=name + " " + lastName
# print(full_name)

# print(full_name[0:3])
# print(full_name.upper())
# print(full_name.replace("Aziz", "Khadija"))
# print(full_name[::-1])
# print(full_name.count("a"))
# sentence="  Hello, welcome to the world of Python programming!  "
# print("\n".join(sentence.split(" ")))


# Intermediate Questions
# messy_name = "   aZIZ   reHMaN   "
# cleaned_name= messy_name.strip().lower().title()     
# #strip is used to remove spaces and title is use first letter capitalize
# print(cleaned_name)
# # Question 2
# email = "azizrehman@gmail.com"
# print(email.find("@"))
# print(email.find("."))
# print(email[:email.find("@")])
# print(email[email.find("@")+1:email.find(".")])      #slicig is also used here
# print(email[:email.find("@")])
# print(email[email.find("@")+1:email.find(".")])
# #Question
# full_name = "Aziz Rehman"
# name=full_name.split()
# print(full_name)
# print(".".join(name[0][0]+name[1][0]))

# # Question
# message = "Python is hard but hard work pays off"
# print(message.replace("hard","***"))
# protocol = "https://"
# domain = "www.python.org"
# page = "/learn"
# print("".join([protocol,domain,page]))

# #Question
# text = "Python programming is amazing"
# print(len(text))
# print(len(text.split()))
# print(text.split()[0] + " " + text.split()[-1])

# user=input("Enter the string:")
# length=len(user)
# if length%2==0:
#     mid=len(user)//2
#     print("Middle character: " + user[mid-1:mid+1])
# else:
#     mid=len(user)//2
#     print("Middle character: " + user[mid])

# print("without first and last character: " + user[1:-1])

# mid=len(user)//2
# first_half=user[:mid]
# second_half=user[mid:]
# reversed_second_half=second_half[::-1]
# print(reversed_second_half + first_half)