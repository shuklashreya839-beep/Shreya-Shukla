a = int(input("Enter the first integer: "))
b = int(input("Enter the second integer: "))
c = int(input("Enter the third integer: "))
if a > b and a > c: 
    print("maximum:", a)
elif b > a and b > c:
    print("maximum:", b)
else:
    print("maximum:", c)  