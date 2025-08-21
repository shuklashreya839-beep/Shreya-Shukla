def print_multiplication_table(a):
    i = 1
    while i <= 10:
        print(f"{a} x {i} = {a * i}")
        i += 1

a = int(input("Enter an integer (A): "))
print_multiplication_table(a)
