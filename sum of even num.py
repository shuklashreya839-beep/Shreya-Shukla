def sum_of_even_numbers(a):
    total = 0
    for i in range(1, a + 1):
        if i % 2 == 0:
            total += i
    return total

a = int(input("Enter a positive integer (A): "))
if a > 0:
    total_sum = sum_of_even_numbers(a)
    print(f"The sum of all even numbers from 1 to {a} is: {total_sum}")
else:
    print("Please enter a positive integer.")
