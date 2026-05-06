mylist = [10,20,30,40,50]
num = int(input("enter a number: "))
found = False

for i in mylist:
    if i == num:
      found = True
      break
if found:
    print("number exists in the list")
else:
    print("number does not exists list")