num = 12345

while num > 0:
    digit = num % 10
    print(digit)
    print(digit, end="")
    num = num // 10
    print(num)