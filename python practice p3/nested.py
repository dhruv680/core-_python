num1 = int(input("enter num1:- "))
num2 = int(input("enter num2:- "))
num3 = int(input("enter num3:- "))

if num1 >= num2:
    if num1 >= num3:
        print("num1 is biggest number.", num1)
    else:
        print("num3 is biggest number.", num3)
else:
    if num2 >= num3:
        print("num2 is biggest number.", num2)
    else:
        print("num3 is biggest number.", num3)