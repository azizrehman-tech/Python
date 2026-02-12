# # Generates numbers one at a time as needed!
# # big_gen = (i**2 for i in range(1000000))
# # print(next(big_gen))  # 0
# # print(next(big_gen))  # 1
# # Only creates numbers when you ask for them!

# # def countdown(n):
# #     while n>0:
# #         yield n
# #         n-=1

# # gen=(countdown(10))
# # print(next(gen))  # 10
# # print(next(gen))  # 9
# # for number in countdown(5):
# #     print(number)   

# # def my_range(current,end):
# #     while current < end:
# #         yield current
# #         current += 1
        
# # for num in my_range(1,10):
# #     print(num,end=" ")
    
# # def fibonacci(n):
# #     a, b = 0, 1
# #     count = 0
# #     while count < n:
# #         yield a
# #         a,b=b,a+b
# #         count += 1
# # for num in fibonacci(10):
# #     print(num, end=" ")

# # def send_value():
# #     received = yield "Ready to receive a value"
# #     print(f"Received: {received}")
# #     received = yield "Ready to receive another value"
# #     print(f"Received: {received}")
# # gen = send_value()
# # print(next(gen))  # Start the generator
# # print(gen.send("Hello"))

    
# # 1. Even numbers generator
# def even_numbers(numbers):
#     for n in numbers:
#         if n % 2 == 0:
#             yield n


# # 2. Odd numbers generator
# def odd_numbers(numbers):
#     for n in numbers:
#         if n % 2 != 0:
#             yield n


# def filter_by_length(words, min_length):
#     for w in words:
#         if len(w) >= min_length:
#             yield w



# def filter_by_score(students, min_score):
#     for s in students:
#         if s["score"] >= min_score:
#             yield s


# nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# words = ["apple", "hi", "banana", "yes", "python"]
# students = [
#     {"name": "Ali", "score": 85},
#     {"name": "Sara", "score": 92},
#     {"name": "Ahmed", "score": 55},
#     {"name": "Fatima", "score": 78},
# ]

# print("Even numbers:")
# for n in even_numbers(nums):
#     print(n)

# print("\nOdd numbers:")
# for n in odd_numbers(nums):
#     print(n)

# print("\nWords length >= 4:")
# for w in filter_by_length(words, 4):
#     print(w)

# print("\nStudents score >= 80:")
# for s in filter_by_score(students, 80):
#     print(s)
# Input: [1, 2, 3, 4]
# commulative_sum=(sum([i for i in range(1,n+1)]) for n in [1,2,3,4])
# for num in commulative_sum:
#     print(num)

# def batch_processor(data,size):
#     for i in range(0,len(data),size):
#         yield data[i:i + size]


# data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# for batch in batch_processor(data, 3):
#     print(batch)