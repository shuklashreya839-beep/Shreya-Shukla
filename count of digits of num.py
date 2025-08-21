def count_digits(n):
    n = abs(n)  
    digit_count = 0
    while n > 0:
        n //= 10  
        digit_count += 1  
    return digit_count

n = int(input("Enter an integer (N): "))
digit_count = count_digits(n)
print(f"The count of digits in {n} is: {digit_count}")