fout=open("Book.txt","w")
fout.write("Welcome to the world of programmers")
fout.close()
f=open("Book.txt","r")
str=f.read()
print(str)
f.close()

