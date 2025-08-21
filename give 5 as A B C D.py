def calculate_average(numbers):
    return sum(numbers) / len(numbers)

numbers = []
for i in range(5):
    num = float(input(f"Enter number {i + 1}: "))
    numbers.append(num)

average = calculate_average(numbers)
print(f"The average of the given numbers is: {average}")