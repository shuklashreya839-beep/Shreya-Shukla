def find_minimum(a, b, c):
    return min(a, b, c)
a = float(input("Enter the first number (A): "))
b = float(input("Enter the second number (B): "))
c = float(input("Enter the third number (C): "))
minimum = find_minimum(a, b, c)
print(f"The minimum number among {a}, {b}, and {c} is: {minimum}")