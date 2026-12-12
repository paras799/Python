str = "demo456@gmail.com"

dig = 0
char = 0
spchar = 0


# for i in range(len(str)):
#     if(str[i].isdigit()):
#             dig+=1
#     elif(str[i].isalpha()):
#         char+=1
  
#     else:
#         spchar+=1

for i in str:
    if i.isdigit():
        dig+=1
    elif i.isalpha():
        char+=1
    else:
        spchar+=1

print("Provided String have ",char," charcters ,", dig," digits ,", spchar ,"Special charcters. " )