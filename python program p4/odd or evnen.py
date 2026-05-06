n = int(input("Enter number: "))
for i in range(1, n+1):
    if i % 2 == 0:
        print(i, "is Even")
    else:
        print(i, "is Odd")