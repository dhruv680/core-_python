age = int(input("enter the number:"))
if age>=18:
    print("there eligble to voting")
elif age>=5:
    total=18-age
    print(f"there not eliglbe to voting waiting for {total} year ")
if age >=10:
    total=18-age
    print("there not eliglbe to voting")
elif age>=15:
    total=18-age
    print("there not eliglbe to voting")
else:
    print(f"there wating for {total}")    
      