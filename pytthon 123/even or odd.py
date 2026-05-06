n = int(input("tell your number :- "))
even = 0
odd = 0
for i in range(1,n+1):
  if  i%2 == 0:  
      even = even + i
      print("even",even)
  else:
      odd = odd + i
      print("odd",odd)
print(f"your even and odd sum are {even} ,  {odd}")