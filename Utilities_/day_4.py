# def age_calculator(age):
#     DAYS_IN_YEAR=365.25
#     HOURS_IN_DAY=24
#     MINUTES_IN_HOURS=60

#     total_days=age*DAYS_IN_YEAR
#     total_hours=total_days*HOURS_IN_DAY
#     total_min=total_hours*MINUTES_IN_HOURS

#     return round(total_days,2),round(total_hours,2),round(total_min,2)

# while True:
#     try:
#         age=float(input("Enter your age in years: "))
#         days,hours,min=age_calculator(age)
#         print("\n You are approx:")
#         print(f"  -  {days} days old")
#         print(f"  -  {hours} hours old")
#         print(f"  -  {min} minutes old\n")
#         again = input("Would you like to try again? (y/n)").strip().lower()
#         if again != 'y':
#             print("Good bye!")
#             break
#     except ValueError:
#         print("Please enter a valid number for age")

def age_calculator(age):
    DAYS_IN_YEAR=365.25
    HOURS_IN_DAY=24
    MINUTES_IN_HOURS=60

    total_days=age*DAYS_IN_YEAR
    total_hours=total_days*HOURS_IN_DAY
    total_min=total_hours*MINUTES_IN_HOURS

    return round(total_days,2),round(total_hours,2),round(total_min,2)

while True:
    try:
        age=float(input("Enter your age in years: "))
        days,hours,min=age_calculator(age)
        print("\n You are approx:")
        print(f"  -  {days} days old")
        print(f"  -  {hours} hours old")
        print(f"  -  {min} minutes old\n")
        again = input("Would you like to try again? (y/n)").strip().lower()
        if again != 'y':
            print("Good bye!")
            break
    except ValueError:
        print("Please enter a valid number for age")
