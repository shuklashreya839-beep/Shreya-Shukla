def sum_of_digits(n):
    n = abs(n) 
    digit_sum = 0
    while n > 0:
        digit_sum += n % 10 
        n //= 10  
    return digit_sum
n = int(input("Enter an integer (N): "))
digit_sum = sum_of_digits(n)
print(f"The sum of the digits in {n} is: {digit_sum}")