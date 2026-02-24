#Practicing the Comprehension:
'''square=[ i*i for i in range(1,5)]
print(square)'''

# cube=[i*i*i  for i in range(1,5)]
# print("cube of each number",cube)

# even_number=[ i for i in range(10) if i%2==0]
# print("list of even number",even_number)

# even_number=[i for i in range(1,20) if i%2==0]
# print(f"list of even number{even_number}")

# even_odd=["Even"if i%2==0 else "Odd" for i in range(1,6)]
# print(even_odd)

# number=int(input("Enter a number:"))
# square=[i*i for i in range(1,number+1)]
# print(square)
# nums = [10, -5, 3, -1, 0]
# nums1=["Positive"if i>=0 else "Negative"  for i in nums ]
# print("list of positive or negative number:",nums1)

# pairs = [(i, j) for i in [1, 2, 3] for j in ['a', 'b']]
# print(pairs) 

# nested = [[1, 2], [3, 4], [5, 6]]
# flat_list = [item for sublist in nested for item in sublist]
# print(flat_list) 

# matrix = [[10, 20], [30, 40], [50, 60]]
# flat_list = [item for sublist in matrix for item in sublist]
# print(flat_list)  
# matrix = [[10, 21], [30, 45], [50, 61]]
# flat_even_list=[item  for sublist in matrix for item in sublist if item%2==0]
# print(flat_even_list)

# words = ["data", "science", "ai", "deep", "learning", "python"]
# new_list=[word  for word in words if len(word)>4]
# print(new_list)  

# data = ["ali@example.com", "hello", "world", "python@gmail.com", "nope", "data123@ai.com"]
# Emails=[email for email in data if "@" in email and "."in email]
# print(f"Emails contains:{Emails}")

# numbers = [1, 2, 3, 4]
# squared_numbers = {nums:nums*nums  for nums in numbers}
# print(squared_numbers)

# fruits = ["apple", "banana", "kiwi"]
# fruits_dic={fruit:len(fruit)  for fruit in fruits}
# print(fruits_dic)

# words = ["cat", "elephant", "dog", "goat", "hippopotamus"]
# new_list={word:len(word)  for word in words if len(word)>3}
# print(new_list)


# words = ["python", "java", "python", "c++", "java", "go"]
# new_list={word for word in words}
# print(new_list)

# items = ["apple", "banana", "apple", "mango", "kiwi", "kiwi"]
# new_list={item for item in items if len(item)>4}
# print(new_list)

# sentence = "AI is the future of intelligent technology"
# new_dic={word:len(word) for word in sentence.split() if len(word)>3}
# print(new_dic)


# sentence = "python is great and python is easy to learn and python is powerful"
# new_dic={word:sentence.count(word)  for word in sentence.split()}
# print(new_dic)

# sentence = "python is great and python is easy to learn and python is powerful"
# new_dic={word:sentence.split().count(word)  for word in set(sentence.split())}
# print(new_dic)

# sentence = "AI will soon revolutionize the tech industry"
# new_list={word:"short" if len(word)<=3 else "medium" if len(word)<=6  else "long" for word in sentence.split() }
# print(new_list)
# students = {
#     "Ali": {"subject": "Math", "score": 85},
#     "Sara": {"subject": "English", "score": 72},
#     "Hassan": {"subject": "Science", "score": 40},
#     "Zara": {"subject": "Math", "score": 92},
#     "Noman": {"subject": "History", "score": 33}
# }
# new_dic={name:info["score"]  for name,info in students.items() if info["score"]>50}
# print(new_dic)

# students = {
#     "Ali": {"subject": "Math", "score": 85},
#     "Sara": {"subject": "English", "score": 72},
#     "Hassan": {"subject": "Science", "score": 40},
#     "Zara": {"subject": "Math", "score": 92},
#     "Noman": {"subject": "History", "score": 33}
# }
# new_dic={subject:[s for s in subject]  for subject,name in students.items() }
# print(new_dic)
# sentence = "Python is awesome and powerful"
# sentence = "Python is awesome and powerful"
# vowels = [ch for ch in sentence.lower() if ch in "aeiou"]
# print(vowels)

# numbers = [5, 12, 7, 20, 3, 18]
# even_odd=[num*2 if num%2==0 else num for num in numbers]
# print(even_odd)

# words = ["apple", "banana", "kiwi", "cherry", "mango"]
# word_counter={word:len(word) for word in words if len(word)>5}
# print(word_counter)

# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
# even=[element for row in matrix for element in row if element%2==0]
# print(even)

# students = {
#     "Ali": [85, 92, 78],
#     "Sara": [58, 69, 71],
#     "Ahmed": [95, 88, 92],
#     "Zain": [45, 62, 50]
# }
# average_score={name:round(sum(score)/len(score),1) for name,score  in students.items() if sum(score)/len(score)>70}
# print(average_score)