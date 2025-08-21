def determine_triangle_type(angle1, angle2, angle3):
    if angle1 + angle2 + angle3 != 180:
        return "Invalid triangle. The sum of angles must be 180 degrees."
    
    if 90 in (angle1, angle2, angle3):
        return "Right triangle"
    elif any(angle > 90 for angle in (angle1, angle2, angle3)):
        return "Obtuse triangle"
    else:
        return "Acute triangle"

angle1 = int(input("Enter the first angle of the triangle: "))
angle2 = int(input("Enter the second angle of the triangle: "))
angle3 = int(input("Enter the third angle of the triangle: "))

triangle_type = determine_triangle_type(angle1, angle2, angle3)
print(triangle_type)