def is_palindrome(a):
    str_a = str(a)
    left = 0
    right = len(str_a) - 1
    
    while left < right: 
        if str_a[left] != str_a[right]:
            return False
        left += 1
        right -= 1
    return True

a = int(input("Enter an integer (A): "))
if is_palindrome(a):
    print(f"{a} is a palindrome.")
else:
    print(f"{a} is not a palindrome.")
