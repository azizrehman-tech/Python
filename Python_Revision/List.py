# name=["Aziz", "Rehman", "Khadija",12,34.5,True]
# Hi=["HI","HELLO",123,45.6,False]
# print(name)
# mix=[name,Hi]
# conta=name+Hi
# print(name,Hi)
# print(conta)
# numbers = [1, 2] * 3
# print(numbers)  # [1, 2, 1, 2, 1, 2]

# count=[12,34,56,78,90]
# count.append(100)   #append is used to add element at the end of the list
# count.remove(12)
# count.insert(2,45)  #insert is used to add element at specific index
# count.pop()         #pop is used to remove last element
# count.sort()        #sort is used to sort the list in ascending order
# count.reverse()     #reverse is used to reverse the list
# print(count)
# count.extend([0,9,8])   #extend is used to add multiple elements at the end of the list
# print(count)
# del count[2:4]
# print(count)
# print(max(count))    #max is used to find the maximum element in the list
# print(min(count))    #min is used to find the minimum element in the list
# print(len(count))    #len is used to find the length of the list
# print(count.count(90)) #count is used to find the count of an element in the list
# print(count.index(78)) #index is used to find the index of an element in the
# count[0:2]=[111,222]   #slicing is used to change multiple elements in the list
# print(count)

# Practicing Questions
# foods=["Pizza", "Burger", "Pasta", "Salad"]
# print(foods[0])  # First food item
# print(foods[-1]) # Last food item
# print(len(foods))
# foods.append("Biryani")
# print(foods)

# #question 2
# numbers= [5, 2, 8, 1, 9, 3]
# numbers.sort()
# print(numbers)
# print(max(numbers)," " ,min(numbers))
# print("Sum:", sum(numbers))

# #7th Question
# Create=["red", "blue", "green", "blue", "yellow"]
# print(Create.count("blue"))
# Create.remove("blue")
# print(Create)

# #8th Question
# numbers=[10,20,30,40,50,60,70,80,90]
# print(numbers[0:3])   # First three elements
# print(numbers[-2:])   # Last two elements
# numbers.reverse()
# print(numbers)

# #9th Question
# numbers=[1,2,3,4,5]
# numbers1=[6,7,8,9,10]
# combined=numbers + numbers1
# print(combined)
# numbers[2]=99
# print(numbers)
# numbers.insert(3,55)
# print(numbers)

# #10th Question
# scores = [45, 78, 92, 67, 88, 54, 91, 73]
# scores.remove(min(scores))
# scores.remove(max(scores))
# print(scores)
# scores.sort()
# print(scores)
# print(sum(scores) / len(scores))
# print(len(scores))

# 11th Question
# students = [
#     ["Ali", 20, "A"],
#     ["Sara", 19, "B"],
#     ["Ahmed", 21, "A"],
#     ["Fatima", 20, "C"]
# ]
# print(students[0][0])        # First student's name
# print(students[3][2]) 
# students[2][2]= "A+"      # Update Ahmed's grade
# students.append(["Zain", 22, "B"])  # Add new student
# print(students)
# print()

# 12th Question
# prices = [299.99, 150.50, 89.99, 450.00, 120.75]
# print(sum(prices))
# print(max(prices))
# print(min(prices))
# discounted = [prices[0]*0.9, prices[1]*0.9, prices[2]*0.9, prices[3]*0.9]
# print(discounted)
#Question 13
# numbers = [10, 20, 30, 40, 50, 60, 70, 80]
# mid = len(numbers) // 2
# first_half = numbers[:mid]           # [10, 20, 30, 40]
# second_half = numbers[mid:]          # [50, 60, 70, 80]

# second_half.reverse()                # [80, 70, 60, 50]
# result = second_half + first_half    # [80, 70, 60, 50, 10, 20, 30, 40]
# print("Final result:", result)

# # Question 14
# sentence = "Python is an amazing programming language"
# words = sentence.split()
# print(words)  # Original

# words.reverse()
# print(words)  # ['language', 'programming', 'amazing', 'an', 'is', 'Python']

# # Capitalize each word individually (manually for now)
# words[0] = words[0].upper()
# words[1] = words[1].upper()
# words[2] = words[2].upper()
# words[3] = words[3].upper()
# words[4] = words[4].upper()
# words[5] = words[5].upper()

# final_sentence = " ".join(words)
# print(final_sentence)  # LANGUAGE PROGRAMMING AMAZING AN IS PYTHON

a = [[0]*3]*3
a[0][0] = 1
print(a)