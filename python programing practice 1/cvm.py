maths = int(input("enter first number:"))
gujarati = int(input("enter second number:"))
english =  int(input("enter third number"))
socialscience = int(input("enter five number"))
science = int(input("enter six number"))
t = maths+gujarati+english+socialscience+science
total=t/5
print(total)
if total>75: 
    print("grade A")
elif gujarati>65:
    print("grade B")
elif total>45:
    print("Grade C")
elif total>35:
    print("Grade D")
elif total>25:
    print("Grade E")
else:
    print("Fail")
     