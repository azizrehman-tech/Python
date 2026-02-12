#comprehension through list
menu=[
    "masala chai",
    "Iced leman tea",
    "ginger chai",
    "masala coffee",
    "Iced quetta chai"
]
iced_tea=[tea for tea in menu]
print(iced_tea)
#comprehension through set
# favourite_chai=[
#     "masala chai",
#     "ginger chai",
#     "green chai",
#     "masala chai",
#     "green chai"
# ]
# unique_chai={ chai for chai in favourite_chai }
# print(unique_chai)

# recipes={
#     "masala chai":["cardamon","cloves","peppar"],
#     "ginger chai":["ginger","black peppar","cloves"],
#     "green chai":["green tea","ginger","peppar"],
#     "masala coffee":["cardamon","sugar","milk"]
# }
# unique_chai={spice for ingredient in recipes.values() for spice in ingredient if len(spice)<8}
# print(unique_chai)

# comprehension through dictionary
# tea_prices_inr={
#     "masala chai":50,
#     "ginger chai":100,
#     "green chai":350,
# }
# tea_prices_usd={tea:price/80 for tea,price in tea_prices_inr.items() }
# print(tea_prices_usd)

# #Generator 
# daily_sales = [5, 10, 12, 7, 3, 8, 9, 15]

# total_cups = sum(sale for sale in daily_sales if sale > 5)

# print(total_cups)
