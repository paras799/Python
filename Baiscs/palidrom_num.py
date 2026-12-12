num = int(input("Enter number : "))
copy_num = num
rev_num = 0

while(num>0):
    ld = num%10
    rev_num = rev_num*10+ld 
    num //=10

if(rev_num==copy_num):
    print("Number is palidromic ! ")
else:
    print("Number is not palidromic ! ")
