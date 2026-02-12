# emoji_fun={
#     "love": "❤️",
#     "happy": "😊",
#     "code": "💻",
#     "tea": "🍵",
#     "music": "🎵",
#     "food": "🍕",
# }
# message=input("Enter your message :").lower().strip()
# updated_words=[]

# for words in message.split():
#     cleaned=words.lower().strip(".,!,?")
#     emoji=emoji_fun.get(cleaned,"")

#     if emoji:
#         updated_words.append(f"{words} {emoji}")
#     else:
#         updated/_words.append(words)

# updated_message=" ".join(updated_words)
# print("\n Enhanced message:\n")
# print(updated_message)

emoji_fun = {
    "love": "❤️",
    "happy": "😊",
    "code": "💻",
    "tea": "🍵",
    "music": "🎵",
    "food": "🍕",
}

message = input("Enter your message: ").lower().strip()

output = []

for word in message.split():
    if word in emoji_fun:
        output.append(f"{word} {emoji_fun[word]}")
    else:
        output.append(word)

print(" ".join(output))
 
