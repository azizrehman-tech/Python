# essential_spices={"cardamom","ginger","cinnamon"}
# optional_spices={"cloves","ginger","black pepper"}
# all_spices=essential_spices | optional_spices
# print(f"all_spices: {all_spices}")
# commaon_spices=essential_spices & optional_spices
# print(f"Common spices: {commaon_spices}")
# only_essential=essential_spices-optional_spices
# print(f"only in essential: {only_essential}")

# Membership in set
# print(f"Is 'ginger' in essential_spices: {'ginger' in essential_spices}")

# Dictionary
#Dictionary is mutable
'''chai_order=dict(type="Quetta chai",size="small",sugar=2)
print(f"chai order: {chai_order}")
chai_recipe={}
chai_recipe["base"]="black tea"
chai_recipe["liquid"]="milk"
print(f"chai recipe: {chai_recipe["base"]}")
print(f"chai recipe: {chai_recipe["liquid"]}")
print(f"chai recipe: {chai_recipe}")'''
# membership in dictionary
# print(f"Is sugar in chai order: {'sugar'in chai_order}")
# chai_order = dict(type="ginger chai", size="medium", sugar=1)
# print(f"order details (keys): {chai_order.keys()}")
# print(f"order details: {chai_order.values()}")
# print(f"order details: {chai_order.items()}")
# last_item=chai_order.popitem()
# print(f"last item removed: {last_item}")
# extra_spices={"cardamom":"ginger","cinnamon":"cloves"}
# chai_order.update(extra_spices)
# print(f"chai order after update: {chai_order}")

# subject={
#     "neme":"Ali",
#     "age": 30,
#     "city":"peshawar",
#     "marks":{"maths": 85, "science": 90, "english": 88}  
# }
# print(f"subject details: {subject['marks']['maths']}")
# customer_note = chai_order.get("size", "NO Note")
# print(f"customer_note is: {customer_note}")

info={
    "name":"Aziz",
    "subject":["maths","java","c++","python"],
    "marks":(76,87,98,67),
    "age": 34,
    "city":"peshawar",
    "hobby":{
        "books reading",
        "playing cricket",
        "watch series on netflix"
    },
   "favourite things":{
       "food":"biryani",
         "drink":"chai",
         "song":"jis ko jo be milta hai",
         "sports":"cricket",
   }
    
}
print(f"info: {info}")
print(f"info name: {info['name']}")
print(f"info subject: {info['subject']}")
print(f"info marks: {info['marks']}")
print(f"info age: {info['age']}")
print(f"info city: {info['city']}")
print(f"info hobby: {info['hobby']}")
print(f"info favourite thing: {info['favourite things']}")

# playing with dictionary
info['name']="khadija"
print(f"Updated info name: {info['name']}")
print(f"Updated info: {info}")
info["surname"]="khan"
info["goals"]=["become AI engineer", "learn data science", "travel the world"]
info["skills"]=["python", "machine learning", "deep learning"]
print(f"Updated info: {info}")
print(len(info))
print(f"favourite food: {info['favourite things']['food']}")
print(f"hobby: {info['hobby']} , favourite song: {info['favourite things']['song']}")
print(f"keys in info: {list(info.keys())}")
print(f"values in info: {info.values()}")
print(f"name: {info.get('name', 'No name found')}")
print(f"class : {info.get('class', 'No name found')}")



