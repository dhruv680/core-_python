mylist = [10,20,30,40,50]
num = int(input("enter a number: "))
i = 0
found = False
while i < len(mylist):
     if mylist[i] == num:
         found = True
         break
     i += 1
if found:
    print("number exists list")
else:
    print("number does not exist list")