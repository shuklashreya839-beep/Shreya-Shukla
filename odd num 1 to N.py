def print_odd_numbers(n):
    for i in range(1, n+1, 2):  
        print(i, end=" ")

n = int(input("Enter a positive integer (N): "))
if n > 0:
    print_odd_numbers(n)
else:
    print("Please enter a positive integer.")
