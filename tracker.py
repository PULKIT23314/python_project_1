#  Name = Pulkit kohli(2501420007)
# Date = Oct 3,2025
# Project = Daily Calories Tracker

INTRO="Hello!! Welcome to my project .\nThis mini project aims to help them build a Python-based CLI (Command Line Interface) tool where they can log their meals and keep track of total calories consumed, compare against a personal daily limit, and save session logs for future tracking."
print(INTRO)


meals = []
calories = []
num_meals = int(input("How many meals did you have today? "))
for i in range(num_meals):
    print(f"\nEnter details for meal {i + 1}:")
    meal_name = str(input("Meal name: "))
    calorie_amount = float(input("Calories (in kcal): "))
    meals.append(meal_name)
    calories.append(calorie_amount)

total_calories = sum(calories)
average_calories = total_calories / len(calories)
daily_limit = float(input("\nEnter your daily calorie limit: "))

if total_calories > daily_limit:
    status_message = " Warning! exceed daily limit"
else:
    status_message = " You are in your daily calorie limit."


print("\n----------- DAILY SUMMARY REPORT -----------\n")
print("Meal Name            Calories")
print("--------------------------------------------")

for i in range(len(meals)):
    print(f"{meals[i]}              {calories[i]}")

print("--------------------------------------------")
print(f"Total:               {total_calories}")
print(f"Average:             {average_calories}")
print(f"Status:              {status_message}")
print("--------------------------------------------")

