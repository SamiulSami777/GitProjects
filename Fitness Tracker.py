import csv

print("Welcome to SaFit")

menu = [
    "1- About",
    "2- Log Workout",
    "3- Log Meals",
    "4- Set Daily Goals",
    "5- Check Goal Progress",
    "6- Quit and Final Report"
]

workout = []
meal = []
goals = {}
progress = {}

cal_take = {
    "Rice": 100,
    "Potato": 150,
    "Chicken": 250,
    "Tomato": 20,
    "Beef": 320,
    "Mutton": 350,
}

# MENU
def print_menu():
    for i in menu:
        print(i)

# ABOUT
def about_app():
    print("\nWelcome to SaFit")
    print("----------------")
    print("This is your Fitness tracking app. Track meals, workouts, goals.\n")

# LOG WORKOUT
def log_workout(exercise, duration, cal_burn):
    workout.append({
        "Exercise": exercise.title(),
        "Duration": duration,
        "Calories Burned": cal_burn
    })

# LOG MEAL
def log_meals(item, quantity):
    item = item.title()
    cal_value = cal_take[item]
    total_cal = cal_value * quantity

    meal.append({
        "Meal": item,
        "Quantity": quantity,
        "Calories Intake": total_cal
    })

# SET GOALS
def log_goals(day, goal_cal):
    goals[day] = goal_cal

# CHECK PROGRESS
def check_progress():

    if len(goals) == 0:
        print("\nNo goals set yet.\n")
        return

    total_burned = sum(w["Calories Burned"] for w in workout)

    print("\nGoal Progress")
    for d, g in goals.items():
        print(f"Goal for {d}: {g} kcal")

        percentage = round((total_burned / g) * 100, 2)

        if total_burned == g:
            print("Perfect! Goal achieved 100%")
        elif total_burned > g:
            print(f"You exceeded your goal! {percentage}% achieved")
        else:
            print(f"You achieved {percentage}% of your goal")

        progress[d] = percentage

    print()

# GROUPING
def group_d(meal_data, workout_data, progress_text):
    return {
        "Meal": meal_data["Meal"] if meal_data else "",
        "Calories Intake": meal_data["Calories Intake"] if meal_data else "",
        "Exercise": workout_data["Exercise"] if workout_data else "",
        "Calories Burn": workout_data["Calories Burned"] if workout_data else "",
        "Progress": progress_text
    }

# FINAL REPORT
def fitness_report():

    # Extract first meal
    meal_data = meal[0] if meal else None

    # Extract first workout
    workout_data = workout[0] if workout else None

    # Extract first progress entry
    progress_text = ""

    for day in progress:
        pct = progress[day]
        progress_text = f"{day}: {pct}%"
        break

    # GROUP EVERYTHING
    summary = group_d(meal_data, workout_data, progress_text)

    # WRITE TO CSV
    with open("fitness.csv", "w", newline="") as file:
        writer = csv.DictWriter(file,
            fieldnames=["Meal", "Calories Intake", "Exercise", "Calories Burn", "Progress"]
        )
        writer.writeheader()
        writer.writerow(summary)

    print("\nReport saved as fitness.csv\n")

# MAIN LOOP
while True:
    print_menu()
    choice = int(input("Enter your choice: "))

    # ABOUT
    if choice == 1:
        about_app()

    # WORKOUT
    elif choice == 2:
        exercise = input("Enter exercise: ").strip().title()
        duration = float(input("Duration (min): "))
        cal_burn = float(input("Calories burned (kcal): "))

        log_workout(exercise, duration, cal_burn)
        print("\nWorkout added successfully.\n")

    # MEALS
    elif choice == 3:
        item = input("Enter meal item: ").strip().title()

        if item not in cal_take:
            calories = float(input(f"Enter calories for {item}: "))
            cal_take[item] = calories

        quantity = float(input("Enter quantity (units): "))
        log_meals(item, quantity)

        print("\nMeal added successfully.\n")

    # GOALS
    elif choice == 4:
        day = input("Enter day (e.g., Monday): ").strip().title()
        goal_burn = float(input("Calorie burn goal (kcal): "))
        log_goals(day, goal_burn)

        print("\nGoal set successfully.\n")

    # CHECK PROGRESS
    elif choice == 5:
        check_progress()

    # QUIT
    elif choice == 6:
        print("\nThank you for using SaFit!")
        print("Generating final report...")
        fitness_report()
        break

    else:
        print("\nInvalid choice.\n")









