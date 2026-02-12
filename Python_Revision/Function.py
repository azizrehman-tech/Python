# def print_line():
#     print("=" * 40)

# print("Start")
# print_line()
# print("Middle")
# print_line()
# print("End")

def get_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

student_score = 85
grade = get_grade(student_score)
print(f"Score: {student_score}, Grade: {grade}")

def calculate_stats(numbers):
    total = sum(numbers)
    average = total / len(numbers)
    count = len(numbers)
    return total, average, count

grades = [85, 90, 78, 92]
sum_val, avg_val, count_val = calculate_stats(grades)
print(f"Sum: {sum_val}")
print(f"Average: {avg_val}")
print(f"Count: {count_val}")

def example(required, *args, default=10, **kwargs):
    print(f"Required: {required}")
    print(f"Args: {args}")
    print(f"Default: {default}")
    print(f"Kwargs: {kwargs}")

example(1, 2, 3, 4, default=20, key1="value1", key2="value2")
# Required: 1
# Args: (2, 3, 4)
# Default: 20
# Kwargs: {'key1': 'value1', 'key2': 'value2'}

num=lambda x:x**2
print(num(5))

data = [(1, 40), (2, 10), (3, 20)]
sorted_data = sorted(data, key=lambda x: x[1])
print(sorted_data)  # [(2, 10), (3, 20), (1, 40)]

numbers = [1, 2, 3]

result = map(lambda x: x * 2, numbers)
print(result)
