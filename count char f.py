f=open("Book.txt",'r')
str=f.read()
l=str.split()
print (l)
count_char=0
for i in l:
    count_char=count_char+len(i)
print(count_char)
f.close()
#count the character from file



