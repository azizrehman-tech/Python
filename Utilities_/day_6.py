# import datetime
# learning=input("What did you learn today ?")
# rating = input("⭐️ rate your productivity today (1-5, optional):").strip()

# now=datetime.datetime.now().strftime("%d/%m/%Y, %H:%M:%S")
# journal_entry=f"\n📅 {now}\n{learning}"
# if rating:
#     journal_entry+=f"\n Productivity Rating:{rating}\n"
# journal_entry+="\n" + "-"*50

# with open("learning_journal_txt","a",encoding="utf-8") as f:
#     f.write(journal_entry)

# print(f"\n your journal entry has been saved to 'learning_journal.txt' file. ")
from datetime import datetime
learning = input("What did you learn today? ")
rating= input("⭐️ Rate your productivity today (1-5, optional): ").strip()
now=datetime.now().strftime("%d/%m/%Y, %H:%M:%S")
journal_entry = f"\n📅 {now}\n{learning}"
if rating:
    journal_entry += f"\n Productivity Rating: {rating}\n"
    journal_entry += "\n" + "-"*50

with open("learning_journal.txt","a",encoding="utf-8") as f:
    f.write(journal_entry)
    print(f"\n Your journal entry has been saved")