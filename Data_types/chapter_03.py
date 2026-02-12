'''chai_type="Quetta chai"
customer_name="Aziz"
print(f"Order for {customer_name}: {chai_type} Please!") ''' 
#indexing and slicing
chai_description="Aromatic and Bold and Spicy"
print(f"First worsd:{chai_description[:8]}")
print(f"Last word: {chai_description[12:]}")
print(f"last  word: {chai_description[::-1]}")
#use special characters in strings
'''print("I'm a \"Python\" programmer")
label_text = "Chai Spécial"
ecoded_label = label_text.encode("utf-8")
print(f"Non Encoded label: {label_text}")
print(f"Encoded label: {ecoded_label}")
decoded_label = ecoded_label.decode("utf-8")
print(f"Decoded label: {decoded_label}")'''


#************************Tupule************************
# Tupule is immutable
# chai_order = ("Quetta chai", "Aziz", 2, "Large")
# print(f"Chai Order: {chai_order}")
# # chai_order[2]="Khadija"    This will raise an error because tupules are immutable
# print(f"Chai Type: {chai_order[0]}")
# masala_spice=("cardamom","cloves","cinamon")
# (spice1, spice2, spice3) = masala_spice
# print(f"Main masla:{spice1},{spice2},{spice3}")
# t1=(1,2,3)
# t2=(4,5,6)
# t3=t1+t2
# print(f"Combined tupule: {t3}")
# print(f"Repeted tupule: {t1*3}")
# print(f"Length of tupule: {len(t3)}")
# print(f"Maximum value in tupule: {max(t3)}")
# print(f"Minimum value in tupule: {min(t3)}")
# print(f"Count of 2 in tupule: {t3.count(2)}")
# print(f"Index of 3 in tupule: {t3.index(3)}")

#swapping values in tupule
'''ginger_ratio, cardamom_ratio = 1,2
print(f"Before swapping:ginge_ratio {ginger_ratio}, cardamom_ratio {cardamom_ratio}")
ginger_ratio,cardamom_ratio=cardamom_ratio,ginger_ratio
print(f"After swapping:ginger_ratio {ginger_ratio}, cardamom_ratio {cardamom_ratio}")'''

#Membership testing in tupule
'''chai_order = ("Quetta chai", "Aziz", 2, "Large")
print(f"Is 'Quetta chai' in chai_order: { 'Quetta chai' in chai_order }")
print(f"Is genger in masala_spice: { 'ginger' in masala_spice }")
print(f"Is cadamon in masala_spice: {'cardamom'in masala_spice}")'''

#*************************List************************
'''A list in Python is a collection of items (elements) that are:
Ordered (the order is maintained)
Changeable (mutable) — you can modify it after its creation
Allow duplicate values '''''

#List is mutable
# ingredients = ["tea leaves", "water", "milk", "sugar"]
# print(f"Ingredientd: {ingredients}")
# ingredients.append("black tea")
# print(f"Ingredient: {ingredients}")
# ingredients.remove("sugar")
# print(f"Ingredientd: {ingredients}")
# ingredients.reverse()
# print(f"Ingredientd: {ingredients}")
# ingredients.sort()
# print(f"Ingredientd: {ingredients}")
# ingredients.insert(1,"honey")
# print(f"Ingredientd: {ingredients}")
# ingredients.pop()
# print(f"Ingredientd: {ingredients}")
# chai_option=["green tea","Quetta special","milk tea"]
# chai_option.extend(ingredients)
# print(f"chai: {chai_option}")

# stri="tomato cucumber onion"
# list=stri.split()
# print(f"List from string: {list}")
# sell=[1,2,3,4,5,6]
# print(f"Maximum sell: {max(sell)}")
# print(f"Minimum sell: {min(sell)}")

# base_liquid=["water","milk"]
# extra_flavor=["ginger"]
# full_liquid_mix=base_liquid+extra_flavor
# print(f"Liquid mix: {full_liquid_mix}")

# strong_brew = ["black tea", "water"] * 3
# print(f"String brew: {strong_brew}")

# raw_spice_data = bytearray(b"CINNAMON")
# raw_spice_data = raw_spice_data.replace(b"CINNA", b"CARD")
# print(f"Bytes: {raw_spice_data}")
# Input: [1, 2, 2, 3, 4, 3, 5, 1]
# def remove_duplicates(input_list):
#     return list(set(input_list))
# unique_list = remove_duplicates([1, 2, 2, 3, 4, 3, 5, 1])
# print(f"List after removing duplicates: {unique_list}")

# numbers = [10, 20, 30, 40]
# print(f"The sum of the numbers is: {sum(numbers)}")
# print(f"The maxixmum number is: {max(numbers)}")
# print(f"The minimum number is: {min(numbers)}")

# numbers = (10, 20, 30)
# number_list = list(numbers)
# number_list.append(40)
# numbers = tuple(number_list)
# print(f"Updated tuple: {numbers}")

# fruits = ("apple", "banana", "cherry", "mango")
# fruits_list=list(fruits)
# fruits_list[1]="orange"
# fruits=tuple(fruits_list)
# print(fruits)

# students = ["Ali", "Sara", "Usman", "Ayesha"]
# marks = (85, 90, 78, 92)

# combined = list(zip(students, marks))
# print(combined)

 

