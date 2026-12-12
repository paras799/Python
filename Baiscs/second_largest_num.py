num = [5,49,8,6,2,13,0]

l = num[0]
sl = num[0]

for i in range(len(num)):
    if(num[i]>l):
        sl = l
        l = num[i]
    elif(num[i]>sl):
        sl = num[i]

print("largest number : ", l ," and 2nd largtest num is : ", sl )   
        
