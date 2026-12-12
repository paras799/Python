num = int(input("Enter number : "))
rev_num = 0

while(num>0):
    ld = num%10
    rev_num = rev_num*10+ld 
    num //=10

print(rev_num)