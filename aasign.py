numbers=[]
numbers1=[]
for i in range (2000,3201):
    if i%7==0 and i%5!=0:
        numbers.append(int(i))
        numbers1.append(str(i))
print(numbers)
print(','.join(numbers1))
