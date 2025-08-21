def determine_grade(percentage):
    if percentage < 25:
        return "D"
    elif 25 <= percentage < 45:
        return "C"
    elif 45 <= percentage < 65:
        return "B"
    elif 65 <= percentage < 85:
        return "A"
    else:
        return "A+"
percentage = float(input("Enter your percentage: "))
grade = determine_grade(percentage)
print(f"Your grade is: {grade}")