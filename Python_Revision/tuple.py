#Question 1:
colors=("red","green","blue","yellow","black")
print(colors[0])   # First color
print(colors[-1])  # Last color
print(len(colors))
middleColor=len(colors)//2
print(colors[middleColor])  # Middle color

#Question 2:
numbers = (10, 20, 30, 40, 50, 60, 70, 80)
print(numbers[:3])    # First three numbers
print(numbers[-3:])   # Last three numbers
print(numbers[2:6])  # Numbers from index 2 to 5
print(numbers[::-1]) # Reversed tuple
print(numbers[::2])  # Every second number
print(numbers[1::2]) # Every second number starting from index 1
print(numbers[-2:1:-1]) # Slicing with negative step

#Question 3:
numbers = (1, 2, 3, 2, 4, 2, 5, 2, 6)
print(numbers.count(2))  # Count occurrences of 2
print(numbers.index(3))  # Index of first occurrence of 3
print(numbers.index(5))
print(len(numbers))    # Length of the tuple

#Question 4:
tuple1 = (42,)
print(type(tuple1))
print(tuple1)
print(len(tuple1))

#Question 5:
student = ("Aziz", 20, "Computer Science", "A")
name, age, major, grade= student
print("Name:", name)
print("Age:", age)
print("Major:", major)
print("Grade:", grade)
#Question 6:
tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)
combined = tuple1 + tuple2
print(combined)
print(tuple1 * 3)
print(tuple1 * 2 + tuple2)

#Question 7:
scores = [85, 90, 78, 92, 88]
score= tuple(scores)
print(score)
print(max(score))
print(min(score))
lists= list(score)
lists.append(95)
print(tuple(lists))

#Question 8:
students = (
    ("Ali", 85),
    ("Sara", 92),
    ("Ahmed", 78),
    ("Fatima", 95)
)
print(students[1][1])  # Sara's score
print(students[2][0])  # Ahmed's name
print(students[0])
print(students[-1][0]) # Last student's name
print(len(students))

#Question 9:
coordinates = (10, 20, 30)
# cordinates[0]=15 gives error because tuples are immutable
new_coordinates=(99,)+ coordinates[1:]
print(coordinates)
print(new_coordinates)

#Question 10:
data = ("Python", 3.11, True, 2024, "Programming", 100)
print(data[0])
print(data[4])
print(data[1::2])
print("Python" in data)
print("Java" not in data)
print(data.index(2024))
print(data[1:4])

#Question 11:
a = 10
b = 20
print("Before swapping:")
print("a:", a)
print("b:", b)
# Swapping values
a, b = b, a
print("a:", a)
print("b:", b)
