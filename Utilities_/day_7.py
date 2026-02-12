# import os
# TASK_FILE="tasks.txt"

# def load_tasks():
#     tasks=[]

#     if(os.path.exists(TASK_FILE)):
#         with open(TASK_FILE,"r",encoding="utf-8") as f:
#             for line in f:
#                 text,status=line.strip().rsplit("||",1)
#                 tasks.append({"text":text,"done":status=="done"})
#     return tasks

# def save_task(tasks):
#     with open(TASK_FILE,"w",encoding="utf-8")as f:
#         for task in tasks:
#             status="done" if task['done'] else "not_done"
#             f.write(f"{task['text']} || {status}\n")


# def display_all_tasks(tasks):
#     if not tasks:
#         print("Not tasks available")
#     else:
#         for i,task in enumerate(tasks,1):
#             checkbox="✔"if task['done'] else " ❌"
#             print(f"{i}.{checkbox} {task['text']}")
#     print()

# def manager():
#     tasks=load_tasks()
#     while True:
#         print("\n------Task List Manager -------")
#         print("1. Add task")
#         print("2. View Tasks")
#         print("3. Mark Task as complete")
#         print("4. Delete task")
#         print("5. Exit")
#         choice=input("Choose an option(1-5): ").strip()

#         match choice:
#             case "1":
#                 text=input("Enter your task: ").strip()
#                 if text:
#                     tasks.append({"text":text, "done":False})
#                     save_task(tasks)
#                 else:
#                     print("Tasks can not be empty")
#             case "2":
#                 display_all_tasks(tasks)
#             case "3":
#                 display_all_tasks(tasks)
#                 try:
#                     num=int(input("Enter the task number to mark:"))
#                     if 1<= num <=len(tasks):
#                         tasks[num-1]["done"]=True
#                         save_task(tasks)
#                         print("task mark as done")
#                     else:
#                         print("Invalid task number.")
#                 except ValueError:
#                     print("Enter the valid number.")
#             case "4":
#                 display_all_tasks(tasks)
#                 try:
#                     num=int(input("Enter the task number to delete:"))
#                     if 1<= num <=len(tasks):
#                         deleted=tasks.pop(num-1)
#                         save_task(tasks)
#                         print(f"task removed:{deleted['text']}")

#                     else:
#                         print("Invalid task number.")
#                 except ValueError:
#                     print("Enter the valid number.")
#             case "5":
#                 print("Exiting the Program...")
#                 break
#             case _:
#                 print("Please choose a valid option.")
            

# manager()

#********************************updated version********************
# import os
# TASK_FILE="tasks.txt"

# def load_tasks():
#     tasks=[]

#     if(os.path.exists(TASK_FILE)):
#         try:
#             with open(TASK_FILE,"r",encoding="utf-8") as f:
#                 for line in f:
#                     if not line:
#                         continue

#                     text,status=line.strip().rsplit("||",1)
#                     tasks.append({"text":text,"done":status=="done"})
#         except Exception as e:
#             print(f"Error reading {TASK_FILE}: {e}")
#     return tasks

# def save_task(tasks):
#     with open(TASK_FILE,"w",encoding="utf-8")as f:
#         for task in tasks:
#             status="done" if task['done'] else "not_done"
#             f.write(f"{task['text']} || {status}\n")


# def display_all_tasks(tasks):
#     if not tasks:
#         print("Not tasks available")
#         return 
#     else:
#         total=len(tasks)
#         done_count=sum(1 for t in tasks if t['done'])
#         not_done=total-done_count
#         print(f"Total: {total}  |  Done: {done_count}  |  Not done: {not_done}\n")

#         for i,task in enumerate(tasks,1):
#             checkbox="✔"if task['done'] else " ❌"
#             print(f"{i}.{checkbox} {task['text']}")
#     print()

# def manager():
#     tasks=load_tasks()
#     while True:
#         print("\n------Task List Manager -------")
#         print("1. Add task")
#         print("2. View Tasks")
#         print("3. Mark Task as complete")
#         print("4. Delete task")
#         print("5. Exit")
#         choice=input("Choose an option(1-5): ").strip()

#         match choice:
#             case "1":
#                 text=input("Enter your task: ").strip()
#                 if text:
#                     tasks.append({"text":text, "done":False})
#                     save_task(tasks)
#                 else:
#                     print("Tasks can not be empty")
#             case "2":
#                 display_all_tasks(tasks)
#             case "3":
#                 display_all_tasks(tasks)
               
                
#                 try:
#                     num=int(input("Enter the task number to mark:"))
#                     if 1<= num <=len(tasks):
#                         tasks[num-1]["done"]=True
#                         save_task(tasks)
#                         print("task mark as done")
#                     else:
#                         print("Invalid task number.")
#                 except ValueError:
#                     print("Enter the valid number.")
#             case "4":
#                 display_all_tasks(tasks)
#                 try:
#                     num=int(input("Enter the task number to delete:"))
#                     if 1<= num <=len(tasks):
#                         deleted=tasks.pop(num-1)
#                         save_task(tasks)
#                         print(f"task removed:{deleted['text']}")

#                     else:
#                         print("Invalid task number.")
#                 except ValueError:
#                     print("Enter the valid number.")
#             case "5":
#                 print("Exiting the Program...")
#                 break
#             case _:
#                 print("Please choose a valid option.")
            

# manager()


import os
TASK_FILE="tasks.txt"
def load_tasks():
    tasks=[]
    if(os.path.exists(TASK_FILE)):
        with open(TASK_FILE,"r",encoding="utf-8")as f:
            for line in f:
                if not line:
                    continue
                text,status=line.strip().rsplit("||",1)
                tasks.append({"text":text,"done":status=="done"})
    return tasks

def save_task(tasks):
    with open(TASK_FILE,"w",encoding="utf-8") as f:
        for task in tasks:
            status="done" if task['done'] else "not_done"
            f.write(f"{task['text']} || {status}\n")

def display_all_tasks(tasks):
    if not tasks:
        print("No tasks available")
        return
    else:
        total=len(tasks)
        done_count=sum(1 for t in tasks if t['done'])
        not_done=total-done_count
        print(f"Total: {total} | Done: {done_count} | Not done: {not_done}\n")
        for i,task in enumerate(tasks,1):
            checkbox="✔" if task['done'] else "❌"
            print(f"{i}.{checkbox} {task['text']}")
    print()

def manager():
    tasks=load_tasks()
    while True:
        print("\n------Task List Manager-------")
        print("1. Add task")
        print("2. View Tasks")
        print("3. Mark Task as complete")
        print("4. Delete task")
        print("5. Exit")
        choice=input("Choose an option(1-5): ").strip()
        match choice:
            case "1":
                text=input("Enter your task: ").strip()
                if text:
                    tasks.append({"text":text,"done":False})
                    save_task(tasks)
                else:
                    print("Tasks cannot be empty")

            case "2":
                display_all_tasks(tasks)

            case "3":
                display_all_tasks(tasks)
                try:
                    num=int(input("Enter the task number to mark:"))
                    if 1<= num <=len(tasks):
                        tasks[num-1]["done"]=True
                        save_task(tasks)
                        print("task mark as done")
                    else:
                        print("Invalid task number")
                except ValueError:
                    print("Enter the valid number")
            
            case "4":
                display_all_tasks(tasks)
                try:
                    num=int(int(input("Enter the number to delete:")))
                    if 1 <= num <= len(tasks):
                        deleted=tasks.pop(num-1)
                        save_task(tasks)
                        print(f"task removed:{deleted['text']}")
                except ValueError:
                    print("Enter the valid number")
                
            case "5":
                print("Exiting the Program...")
                break
            case _:
                print("Please choose a valid option.")
    
manager()

                
                    






