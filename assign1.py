s=input("enter the sentance:")
L=0
D=0
for char in s:
    if char.isalpha():
        L +=1
    elif char.isdigit():
        D +=1
print(f"letters:{L} , digits :{D}")
