"""
 Challenge: Friendship Compatibility Calculator

Build a Python script that calculates a fun "compatibility score" between two friends based on their names.

Your program should:
1. Ask for two names (friend A and friend B).
2. Count shared letters, vowels, and character positions to create a compatibility score (0-100).
3. Display the percentage with a themed message like:
   "You're like chai and samosa — made for each other!" or 
   "Well... opposites attract, maybe?"

Bonus:
- Use emojis in the result
- Give playful advice based on the score range
- Capitalize and center the final output in a framed box
"""

def friendship_calculator(name1,name2):
    name1,name2=name1.lower(),name2.lower()
    score=0
    shared_letter=set(name1) & set(name2)
    vowel=set('aeiou')
    score+=len(shared_letter)*5
    score += len(shared_letter & vowel) * 10
    return min(score,100)

def friendship_message(score):
    if score > 80:
        return "You're like chai and samosa — made for each other! ☕🍢"
    elif score > 50:
        return "Great vibes! You two click well. 😎"
    elif score > 30:
        return "Well... opposites attract, maybe? 🤔"
    else:
        return "Hmm, might need some effort to get along! 😅"

def run_friendship():
    print("❤️ Friendship Compatibility calculator ❤️")
    name1 = input("Enter first name: ")
    name2 = input("Enter second name: ")
    score=friendship_calculator(name1,name2)
    print(f"\nFriendship score: {score}%")
    print(friendship_message(score))
run_friendship()
