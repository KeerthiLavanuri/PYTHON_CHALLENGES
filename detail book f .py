fout=open("Book.txt","w")
n=int(input("how many records you want to erite in file?:"))
for i in range (n):
    print("Enter details of records:",i+1)
    title=input("enter the title of book :")
    price=float(input("enter the price of the book:"))
    record=title+" , "+str(price)+'\n'
    fout.write(record)
fout.close()
with open("Book.txt","r") as f:
    print(f.read())
