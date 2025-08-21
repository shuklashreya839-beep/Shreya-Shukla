def is_valid_triangle(angle1, angle2, angle3):
    if angle1 + angle2 + angle3 == 180:
        return "The triangle is valid."
    else:
        return "The triangle is not valid."
angle1 = int(input("Enter the first angle of the triangle: "))
angle2 = int(input("Enter the second angle of the triangle: "))
angle3 = int(input("Enter the third angle of the triangle: "))
result = is_valid_triangle(angle1, angle2, angle3)
print(result)