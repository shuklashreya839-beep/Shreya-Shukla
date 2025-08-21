def get_day_name(day_number):
    days = {
        1: "Sunday",
        2: "Monday",
        3: "Tuesday",
        4: "Wednesday",
        5: "Thursday",
        6: "Friday",
        7: "Saturday"
    }
    return days.get(day_number, "Invalid input! Please enter a number between 1 and 7.")

day_number = int(input("Enter a number (1-7): "))

day_name = get_day_name(day_number)
print(day_name)