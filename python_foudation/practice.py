# square=[]
# for i in range(5):
#     square.append(i**2)
# print(square)

# squares=[i**2 for i in range(5)]
# print(squares)

# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# even=[]
# for x in numbers:
#     if x%2==0:
#         even.append(x)
# print(even)

# even=[i for i in numbers if i%2==0]
# print(even)

# big=[i for i in numbers if i >5]
# print(big)

# result=[i for i in numbers if i%2==0 and i >4 ]
# print(result)
# mul_results=[ i for i in numbers if i%2==0 or i%3==0]
# print(mul_results)

'''Position changes when using else in list and condition comes in end when else not in sentences'''
# numbers = [1, 2, 3, 4, 5]
# num=[]
# label=["even" if x%2==0 else "odd" for x in numbers]
# print(label)
# for x in numbers:
#     if x%2==0:
#         num.append("even")
#     else:
#         num.append("odd")
# print(num)


# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
# flat=[row for i in matrix for row in i]
# print(flat)
# num=[]
# for i in matrix:
#     for row in i:
#         num.append(row)
# print(num)

# matrix=[[0 for col in range(3)] for i in range(3)]
# print(matrix)
# matrix = [[0 for col in range(3)] for row in range(3)]
# print()
# print(matrix)
# num=[]
# for i in range(3):
#     rows=[]
#     for j in range(3):
#         rows.append(f"row {i} col {j}")
#     num.append(rows)
# print(num)

# table=[[i*j for j in range(1,6)]for i in range(1,6)]
# for row in table:
#     print(row)

# words = ["hello", "world", "python"]
# lists=[word.upper() for word in words]
# print(lists)

# length=[(word.upper(), len(word)) for word in words]
# print(length)

# def square(num):
#     return num**2
# numbers=[1,2,3,4,5]
# squares=[square(x) for x in numbers]
# print(squares)

# fruits = ["apple", "banana", "cherry"]
# num=[(i,fruit) for i,fruit in enumerate(fruits,1)]
# print(num)

# numbers = [10, 20, 30, 20, 40, 20]
# num=[i for i ,number in enumerate(numbers,1) if number==20]
# print(num)

# numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
# print(numbers[:5])
# print(numbers[3:])
# print(numbers[2:7])
# print(numbers[::2])
# print(numbers[1::2])

#Negative Indexing
# print(numbers[-1])
# print(numbers[-3:])
# print(numbers[:-2]) # excluding last two elements
# print(numbers[-3:-1])

# numbers = [1, 2, 3, 4, 5]
# print(numbers[::-1]) # reverse the list

# #Reverse the specific portion of list
# print(numbers[1:4][::-1])

# string="Python Foundation"
# print(string[::-1])

# Modify the list using slicing
# numbers = [1, 2, 3, 4, 5]
# numbers[1:4]=[20,30,45]
# print(numbers)
# numbers[2:2]=[100,150,200]
# print(numbers)
# numbers[1:4]=[]
# print(numbers)

# original=[1,2,3]
# copy=original[:]
# print(copy)

# numbers=[1,2,3,4,5,6,7,8]
# mid=len(numbers)//2
# first_half=numbers[:mid]
# second_half=numbers[mid:]

# Rotate the list
# items=[1,2,3,4,5]
# rotated=items[2:] + items[:2]
# print(rotated)

#Practice
# numbers=[1, 2, 3, 4, 5]
# doubled=[i*2 for i in numbers]
# print(doubled)

# mixed = [-3, 5, -1, 8, -2, 10, 0]
# positive_num=[i for i in mixed if i > 0]
# print(positive_num)

# data = [10, 20, 30, 40, 50, 60, 70]
# print(data[-4:][::-1])

# celsius = [0, 10, 20, 30, 40]
# frenheit=[c*9/5+32 for c in celsius ]
# print(frenheit)

# words = ["hi", "hello", "world", "python", "is", "amazing"]
# len_word=[word.upper() for word in words if len(word)>4]
# print(len_word)

# numbers = [5, -3, 8, -1, 0, -7, 12]
# nums=[0 if num<0 else num for num in numbers ]
# print(nums)

# word = "radar"
# words=word[::-1]
# print(words==word)

# word = "hello"
# words=word[::-1]
# print(words==word)

# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
# flat=[num for row in matrix for num in row if num%2==0]
# print(flat)

# text = "Hello World"
# vowels=[i for i, char in enumerate(text) if char.lower() in 'aeiou']
# print(vowels)
# numbers = [1, 2, 3, 4, 5, 6, 7, 8]
# square=[(i,num**2)for i,num in enumerate(numbers) if num%2==0]
# print(square)

# original = [1, 2, 3, 4, 5, 6]
# mid = len(original) // 2
# first_half = original[:mid]
# second_half = original[mid:]
# rotated = second_half + first_half
# print(rotated)

# items = [1, 2, 2, 3, 1, 4, 5, 3, 6]
# seen=[]
# for i in items:
#     if i not in seen:
#         seen.append(i)
# print(seen) 

# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]
# transposed = [[row[i] for row in matrix] for i in range(len(matrix))]
# print(transposed)


# numbers = [1, 2, 3, 4]
# sum_=[(a,b)for a in numbers for b in numbers if (a+b)%2==0]
# print(sum_)

# for a in numbers:
#     for b in numbers:
#         if( a + b ) % 2 == 0:
#             print((a, b),end=", ")

data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
n = 3

chunks = [data[i:i+n] for i in range(0, len(data), n)]
print(chunks)

[2, 6, 4, 2, 6]
# Using dict.fromkeys() - preserves order
items = [1, 2, 2, 3, 1, 4, 5, 3, 6]
unique = list(dict.fromkeys(items))
print(unique)  # [1, 2, 3, 4, 5, 6]
