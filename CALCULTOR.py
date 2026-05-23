def add():
    a=10
    b=20
    print(a+b)
def sub():
    a=10
    b=20
    print(a-b)
def mul():
    a=10
    b=20
    print(a*b)
def div():
    a=10
    b=20
    print(a/b)
print("welcome")
flag="y"  
while(flag=="y"):
     print("1_add")
     print("2_subtract")
     print("3_multiplication")
     print("4_division")
     print("5_exit")
     choice=int(input("enter your choice:"))

     if choice==1:
        add()
     elif choice==2:
        sub()
     elif choice==3:
        mul()
     elif choice==4:
        div()
     else:
        print("GOOD BYE")
     flag=input("do you want to continue(y/n)")
     print(flag)
     if (flag=="n"):
        print("THANK YOU")

