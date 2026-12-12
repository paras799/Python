str = (input("Enter string : "))

isPalidrom = True

for i in range(int(len(str)/2)):
    if(str[i]!=str[len(str)-1-i]):
        isPalidrom = False

if(isPalidrom) : print("String "+str +" is palidrom. ")
else : print("String "+str +" not is palidrom. ")
