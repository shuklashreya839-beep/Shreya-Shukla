a = int(input("Enter the base (a): "))
b = int(input("Enter the exponent (b): "))
ans = 1
for i in range(b):
    ans *= a  
print(ans, end="")