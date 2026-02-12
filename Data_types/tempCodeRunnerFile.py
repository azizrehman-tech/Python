#Membership testing in tupule
'''chai_order = ("Quetta chai", "Aziz", 2, "Large")
print(f"Is 'Quetta chai' in chai_order: { 'Quetta chai' in chai_order }")
print(f"Is genger in masala_spice: { 'ginger' in masala_spice }")
print(f"Is cadamon in masala_spice: {'cardamom'in masala_spice}")'''

#*************************List************************
#List is mutable
ingredients = ["tea leaves", "water", "milk", "sugar"]
print(f"Ingredientd: {ingredients}")
ingredients.append("black tea")
print(f"Ingredient: {ingredients}")
ingredients.remove("sugar")
print(f"Ingredientd: {ingredients}")
ingredients.reverse()
print(f"Ingredientd: {ingredients}")
ingredients.sort()
print(f"Ingredientd: {ingredients}")
ingredients.insert(1,"honey")
print(f"Ingredientd: {ingredients}")
ingredients.pop()
print(f"Ingredientd: {ingredients}")
chai_option=["green tea","Quetta special","milk tea"]
chai_option.extend(ingredients)
print(f"chai: {chai_option}")


sell=[1,2,3,4,5,6]
print(f"Maximum sell: {max(sell)}")
print(f"Minimum sell: {min(sell)}")

base_liquid=["water","milk"]
extra_flavor=["ginger"]
full_liquid_mix=base_liquid+extra_flavor
print(f"Liquid mix: {full_liquid_mix}")

strong_brew = ["black tea", "water"] * 3
print(f"String brew: {strong_brew}")

raw_spice_data = bytearray(b"CINNAMON")
raw_spice_data = raw_spice_data.replace(b"CINNA", b"CARD")
print(f"Bytes: {raw_spice_data}")



 

