def find_maximum(a, b):
    return max(a, b)
a = float(input("Enter the first number (A): "))
b = float(input("Enter the second number (B): "))

maximum = find_maximum(a, b)
print(f"The maximum number between {a} and {b} is: {maximum}")