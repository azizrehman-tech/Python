#Question 1:
fruits={"apple", "banana", "cherry","grapes"}
print(fruits)
print(len(fruits))
fruits.add("mango")
print(fruits)
fruits.add("apple")   #adding duplicate element will have no effect
print(fruits)

#Question 2:
numbers = [1, 2, 2, 3, 4, 4, 4, 5, 6, 6, 7, 8, 8, 9]
number=set(numbers)
print(number)
print(len(number))
lists=list(number)
lists.sort()
print(lists)

#Question 3:
languages = {"Python", "Java", "JavaScript", "C++", "Ruby"}
print("Python" in languages)
print("PHP" in languages)
print("Go" not in languages)
print(languages)

#Question 4:
empty=set()
print(type(empty))
empty.add(10)
empty.add(20)
empty.add(30)
empty.add(40)
empty.add(50)
empty.remove(30)
empty.discard(60)   #discard will not raise error if element not found
# empty.remove(100)  #remove will raise error if element not found
print(empty)

#Question 5:
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
print("Union:", set1 | set2)               # Union
print("Intersection:", set1 & set2)        # Intersection

#Question 6:
math_students = {"Ali", "Sara", "Ahmed", "Fatima", "Zain"}
physics_students = {"Sara", "Ahmed", "Omar", "Layla", "Zain"}
both_subjects = math_students & physics_students
print("Students in both subjects:", both_subjects)

#Question 7:
group_a = {"Ali", "Sara", "Ahmed", "Fatima"}
group_b = {"Sara", "Ahmed", "Zain", "Omar"}
only_in_a = group_a - group_b
only_in_b = group_b - group_a
print("Only in Group A:", only_in_a)
print("Only in Group B:", only_in_b)

#Question 8:
all_students = {"Ali", "Sara", "Ahmed", "Fatima", "Zain", "Omar"}
honors_students = {"Sara", "Ahmed", "Fatima"}
print(honors_students.issubset(all_students))
print(all_students.issuperset(honors_students))

#quwstion 9:
morning = {"Ali", "Sara", "Ahmed"}
evening = {"Fatima", "Zain", "Omar"}
overlap = {"Sara", "Ahmed", "Fatima", "Hassan"}
print(morning.isdisjoint(evening))
print(morning.isdisjoint(overlap))

#Question 10
my_skills = {"Python", "HTML", "CSS"}
new_skills = {"JavaScript", "SQL", "Git"}
course_skills = {"Python", "Django", "REST API"}
my_skills.update(new_skills)
print(my_skills)
my_skills|=course_skills   #new thing is added
print(my_skills)

#Question 11
numbers = {10, 20, 30, 40, 50}
print(numbers.pop())  # Removes and returns an arbitrary element
print(numbers)
numbers.clear()
print(numbers)        # Should print an empty set

#Question 12
text = "hello world"
sets=set(text)
print(sets)
print(len(sets))

#Question 13
ali_friends = {"Sara", "Ahmed", "Fatima", "Zain", "Omar"}
sara_friends = {"Ali", "Ahmed", "Layla", "Zain", "Hassan"}
ahmed_friends = {"Ali", "Sara", "Fatima", "Omar", "Layla"}
common_friends=ali_friends & sara_friends & ahmed_friends
print(common_friends)
total_unique_friends=ali_friends | sara_friends | ahmed_friends
print(total_unique_friends)
print(ali_friends-sara_friends)
#Question 14
emails = [
    "ali@gmail.com",
    "sara@yahoo.com",
    "ahmed@gmail.com",
    "fatima@outlook.com",
    "zain@gmail.com",
    "omar@yahoo.com"
]
domain1=emails[0].split("@")[1]
domain2=emails[1].split("@")[1]
domain3=emails[2].split("@")[1]
domain4=emails[3].split("@")[1]
domain5=emails[4].split("@")[1]
domain6=emails[5].split("@")[1]
domains={domain1,domain2,domain3,domain4,domain5,domain6}
print(domains)