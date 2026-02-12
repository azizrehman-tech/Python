
for numbers in  range(1,11):
    print(f"chai is serve: {numbers}")
    
  
            #Question 1
'''You are developing a feature in an educational app that displays multiplication tables.
Tasks:
Write a function named multiplication_table that takes a single integer argument number.
Using a for loop and range(), generate the multiplication table for number from 1 to 10.
Return a list of strings in the following format:
"number x i = result"
(Example: "3 x 4 = 12")'''

# def multiplication_table(number):
#     result = []
#     for i in range(1, 11):
#         result.append(f"{number} x {i} = {number * i}")
#     return result
"""orders=["Aziz","Hitesh","Aman","Ahmad"]
for name in orders:
    print(f"Orders ready for {name}")"""
# menu=["lemon","Green","Black","Mint"]
# for idx,item in enumerate(menu, start=1):
#     print(f"{idx}:{item} chai.")
   
     #Question 2
"""ou’re improving the UX of a task management app by numbering the user’s task list automatically.
Tasks:
Define a function generate_numbered_tasks that takes a list of task names.
Use the enumerate() function to loop through the list with numbering starting from 1.
Format each task as "1. Task Name" and return the final list."""
#code
# def generate_numbered_tasks(tasks: list[str]) -> list[str]:
# 	# Write your code below this line
#     numbered_tasks = []
#     for index, task in enumerate(tasks, start=1):
#         numbered_tasks.append(f"{index}. {task}")
#     return numbered_tasks
# customers=["Aziz","Hitesh","Aman","Ahmad"]
# bills=[100,200,300,400]
# for name,bill in zip(customers,bills):
#     print(f"{name} paid: {bill}")
"""You’re building a simple student report generator that combines names and scores.
Tasks:
Define a function generate_score_report that takes two lists — one with student names and one with their scores.
Use the zip() function to pair each student with their score.
Return a list of strings in the format "Name scored X marks"""

'''def generate_score_report(names: list[str], scores: list[int]) -> list[str]:
    # Write your code below this line
    report = []
    for name, score in zip(names, scores):
        report.append(f"{name} scored {score} marks")
    return report'''
    
