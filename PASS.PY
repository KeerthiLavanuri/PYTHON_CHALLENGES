english=float(input("please enter english marks: "))
math=float(input("please enter math marks: "))
computers=float(input("please enter computers marks: "))
physics=float(input("please enter physics marks: "))
chemistry=float(input("please enter chemistry marks: "))
if english>100 or math>100 or physics >100 or computers>100 or chemistry>100:
   print("one of the marks is greater than 100....please check and enter valid value")
else:
    total=english+math+physics+computers+chemistry
    percentage = (total/500)*100
    print("total marks = %.2f"%total)
    print("marks percentage = %.2f"%percentage)
    if (percentage  >=90):
        print("A Grade ")
    elif (percentage  >=80):
        print("B Grade ")
    elif (percentage  >=70):
        print("C Grade ")
    elif (percentage  >=60):
        print("D Grade ")
    elif (percentage  >=40):
        print("E Grade ")
    else:
        print("FAIL ")


        
    

     
