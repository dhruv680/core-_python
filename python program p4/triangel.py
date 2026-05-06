column = int(input("enter the rows"))

for i in range(1, column + 1):
    for j in range(i):
        print("*", end="")
    print()   # ✅ move this outside inner loop5