def print_natural_numbers_reverse(n):
    while n > 0:
        print(n, end=" ")
        n -= 1

n = int(input("Enter a positive integer (N): "))
if n > 0:
    print_natural_numbers_reverse(n)
else:
    print("Please enter a positive integer.")
