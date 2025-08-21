def print_even_numbers(n):
    for i in range(1, n + 1): 
        if i % 2 == 0:  
            print(i, end=" ")  
n = int(input("Enter a positive integer (N): "))
if n > 0:
    print_even_numbers(n) 
else:
    print("Please enter a positive integer.")