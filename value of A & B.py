def calculate_power(a, b):
    result = 1
    i = 0
    while i < b:
        result *= a
        i += 1
    return result

a = int(input("Enter the base (A): "))
b = int(input("Enter the exponent (B): "))
result = calculate_power(a, b)
print(f"The value of {a}^{b} is: {result}")
