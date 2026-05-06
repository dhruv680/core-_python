a  = int(input("tell your number"))
rev = 0 
while a > 0:
    rev = rev *10 + a % 10
    print(rev)
    a = a//10
    print(a)
    
    print(rev)
    