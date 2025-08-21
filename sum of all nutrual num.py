def sum_of_natural_numbers(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total

n = int(input("Enter a positive integer (N): "))
if n > 0:
    total_sum = sum_of_natural_numbers(n)
    print(f"The sum of all natural numbers from 1 to {n} is: {total_sum}")
else:
    print("Please enter a positive integer.")
