apple = int(input("enter first number"))
banana =int(input("enter second number"))
mango = int(input("enter third number"))
checku = int(input("enter five number"))
kavi = int(input("enter six number"))
t = apple+banana+mango+checku+kavi
# total= t/5
print(t)
if t<=100:
    tt=t-10
    print(f"price in Large{tt}")
elif t>42:
    print("price in Avarge")
elif t>80:
    print("price in large")
elif t>30:
    print("price in high")
else:
     print("price in lower")
    