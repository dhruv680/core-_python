import random

num = random.randint(1,12)

tries = 0

while True:
    guess = int(input("please guess your number :- "))
    if num == guess:
        tries += 1 
        print(f"you are right you guessed the number in {tries} tries")
        break
    elif num < guess:
        print("go a little lower")
        tries += 1
    elif num > guess:
        print("go a little higher")
        tries += 1