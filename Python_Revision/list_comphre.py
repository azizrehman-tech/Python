# Create a list of squares
# squares = []
# for i in range(10):
#     squares.append(i ** 2)
# print(squares)
#short way
# square=[i**2 for i in range(10)]
# print(square)

# numbers = [1, 2, 3, 4, 5]
# double=[num*2 for num in numbers]
# print(double)

# words = ["hello", "world", "python"]
# Uppercase=[word.upper() for word in words]
# print(Uppercase)

# students = [
#     {"name": "Ali", "score": 85},
#     {"name": "Sara", "score": 92},
#     {"name": "Ahmed", "score": 78}
# ]
# names=[student['name'] for student in students]
# print(names)
# for student in students:
#     print(student['name'])

# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# num=[i for i in numbers if i%2==0]
# print(num)

# words = ["cat", "elephant", "dog", "butterfly", "ant"]
# longest=[word for word in words if len(word)>3]
# print(longest)

# numbers = [1, 2, 3, 4, 5]
# even_odd=["even" if num%2==0 else "odd" for num in numbers]
# print(even_odd)

# scores = [85, 45, 92, 58, 73]
# pass_fail=["Fail"if score<=60 else "Pass" for score in scores]
# print(pass_fail)

# numbers = [5, -3, 0, 8, -1, 0, 4]
# num=["Positive" if number>0 else "Negative" if number<0 else "Zero"for number in numbers]
# print(num)

# def calculate_grade(score):
#     if score >= 90:
#         return "A"
#     elif score >= 80:
#         return "B"
#     elif score >= 70:
#         return "C"
#     elif score >= 60:
#         return "D"
#     else:
#         return "F"
# scores = [85, 92, 67, 78, 95]
# numbers=[calculate_grade(score) for score in scores]
# print(numbers)
#*************************Playing with string**************************
# words = ["Python", "is", "awesome"]
# number=[word[0]  for word in words]
# print(number)
# length=[len(word) for word in words]
# print(length)

# sentence = "Hello World from Python"
# letters=[char for word in sentence.split() for char in word]
# print(letters)

# square=[i**2 for i in range(10)]
# print(square)

# even=[i for i in range(21) if i%2==0]
# print(even)
# table=[5*i for i in range(1,11)]
# print(table)

#  DICTIONARY COMPREHENSIONS
names = ["Ali", "Sara", "Ahmed"]
scores = [85, 92, 78]

# student_scores = {}
# for i in range(len(names)):
#     student_scores[names[i]] = scores[i]

# print(student_scores)
# student_scores={name:score for name,score in zip(names,scores)}
# print(student_scores)

# square={i:i**2 for i in range(1,11)}
# print(square)

# words = ["apple", "banana", "cherry"]
# length={word:len(word) for word in words}
# print(length)

# scores = {"Ali": 85, "Sara": 92, "Ahmed": 67, "Fatima": 78}
# high_scores={name:score for name,score in scores.items() if score >=80}
# print(high_scores)

# original = {"a": 1, "b": 2, "c": 3}
# inverted={key:value for key,value in original.items()}
# print(inverted)

#SET COMPREHENSIONS
# numbers = [1, 2, 2, 3, 3, 3, 4, 4, 5]
# num={num**2 for num in numbers}
# print(num)

#Generator Expression
# num=(i**2 for i in range(11))
# print(list(num))
# for number in num:
#     print(number,end=" ")

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
# flat = []
# for row in matrix:
#     for num in row:
#         flat.append(num)

# print(flat)
# flat=[num for row in matrix for num in row]
# print(flat)
# flat=(num for row in matrix for num in row)
# print(list(flat))
contacts = [
    {"name": "Ali", "phones": ["123", "456"]},
    {"name": "Sara", "phones": ["789", "012"]}
]
all_phones=[phone for contact in contacts for phone in contact['phones']]
print(all_phones)