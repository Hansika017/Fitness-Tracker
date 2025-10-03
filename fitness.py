import json
import os
from datetime import datetime

# File to store fitness data
DATA_FILE = "fitness_data.json"

# Load existing data or initialize new
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    else:
        return {
            "goals": {
                "daily_calories": 500,
                "weekly_workouts": 5
            },
            "logs": []
        }

# Save data to file
def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

# Log a workout
def log_workout(data):
    date = datetime.today().strftime("%Y-%m-%d")
    activity = input("Enter activity (e.g., Running, Yoga): ")
    duration = int(input("Duration (in minutes): "))
    calories = int(input("Calories burned: "))
    
    data["logs"].append({
        "date": date,
        "activity": activity,
        "duration": duration,
        "calories": calories
    })
    save_data(data)
    print("✅ Workout logged!\n")

# View today's progress
def view_today_progress(data):
    today = datetime.today().strftime("%Y-%m-%d")
    today_logs = [log for log in data["logs"] if log["date"] == today]
    total_calories = sum(log["calories"] for log in today_logs)
    
    print(f"\n🔥 Today's Calories Burned: {total_calories}")
    if total_calories >= data["goals"]["daily_calories"]:
        print("🎉 You reached your daily calorie goal!\n")
    else:
        print(f"➡️ Burn {data['goals']['daily_calories'] - total_calories} more calories to hit your goal.\n")

# Set fitness goals
def set_goals(data):
    daily = int(input("Set daily calorie goal: "))
    weekly = int(input("Set weekly workout goal: "))
    data["goals"]["daily_calories"] = daily
    data["goals"]["weekly_workouts"] = weekly
    save_data(data)
    print("✅ Goals updated!\n")

# View weekly progress
def view_weekly_progress(data):
    logs = data["logs"]
    recent_logs = logs[-7:] if len(logs) >= 7 else logs
    workouts_done = len(recent_logs)
    total_cals = sum(log["calories"] for log in recent_logs)
    
    print(f"\n📅 Workouts in last 7 logs: {workouts_done}")
    print(f"🔥 Calories burned: {total_cals}")
    if workouts_done >= data["goals"]["weekly_workouts"]:
        print("🎯 Weekly workout goal reached!\n")
    else:
        print(f"➡️ {data['goals']['weekly_workouts'] - workouts_done} more workouts to meet weekly goal.\n")

# Main program loop
def main():
    data = load_data()
    while True:
        print("===== FITNESS TRACKER =====")
        print("1. Log Workout")
        print("2. View Today's Progress")
        print("3. View Weekly Progress")
        print("4. Set Fitness Goals")
        print("5. Exit")
        choice = input("Choose an option: ")

        if choice == '1':
            log_workout(data)
        elif choice == '2':
            view_today_progress(data)
        elif choice == '3':
            view_weekly_progress(data)
        elif choice == '4':
            set_goals(data)
        elif choice == '5':
            print("👋 Exiting Fitness Tracker. Stay healthy!")
            break
        else:
            print("❌ Invalid option. Please choose again.\n")

if __name__ == "__main__":
    main()
