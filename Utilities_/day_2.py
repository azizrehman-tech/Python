# import textwrap
# name=input("Enter your name ? ").strip()
# profession=input("Enter your profession ? ").strip()
# passion=input("Enter your passion in one line ? ").strip()
# emoji=input("Enter your favourite emoji ? ").strip()
# website=input("Enter your website ? ").strip()

# print("\n Choose your style: ")
# print("1. Simple lines ")
# print("2. Vertical flair ")
# print("3. Emoji sandwich ")

# style=input("Enter 1, 2 or 3: ").strip()

# def bio_generate(style):
#     if style=="1":
#         return f"{emoji} {name} | {profession} \n💥 {passion} \n {website}"
#     elif style=="2":
#         return f"{emoji} {name} \n {profession}🌓\n {passion} \n {website}🤞"
#     elif style=="3":
#         return f"{emoji*3}\n {name} - {profession}\n {passion}\n {website}\n {emoji*3}"
#     else:
#         return "Invalid option."
    
# bio=bio_generate(style)
# print("\n Your stylish bio:\n")
# print("*"*50)
# print(textwrap.dedent(bio))
# print("*"*50)

# save=input("Do you want to save this bio in text file?(y/n)").lower()
# if save=="y":
#     filname=f"{name.lower().replace(' ','_')}_bio_text"
#     with open(filname,"w",encoding="utf-8")as f:
#         f.write(bio)
#     print("file sucessfully saved.")


  
import textwrap
name=input("Enter your name ? ").strip()
profession=input("Enter your profession ? ").strip()
passion=input("Enter your passion in one line ? ").strip()
emoji=input("Enter your favourite emoji ? ").strip()
website=input("Enter your website ? ").strip()

print("\n Choose your style: ")
print("1. Simple lines ")
print("2. Vertical flair ")
print("3. Emoji sandwich ")

style=input("Enter 1,2,3 :")

def bio_gen(style):
    if style=="1":
        return f"{name} {profession} 🤞\n {passion} 🙌 {emoji} \n {website}"
    elif style=="2":
        return f"{name} | {profession}  ❤ | {passion} | {website}"
    elif style=="3":
         return f"{emoji*3}\n {name} - {profession}\n {passion}\n {website}\n {emoji*3}"
    else:
        return f"Invalid option"
    
bio=bio_gen(style)
print("\n Your stylish bio:\n")
print("*"*50)
print(textwrap.dedent(bio))
print("*"*50)
save=input("Do you want to save in file(y/n)").strip().lower()
if save=="y":
    file_name=f"{name.lower().replace(" ","_")}_bio_text"
    with open(file_name,"w",encoding="utf-8") as f:
        f.write(bio)
        print("File save sucessfully")




