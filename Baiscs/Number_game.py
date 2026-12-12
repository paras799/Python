
import random

random_number = random.randint(1,10)

tries = 0

while True:
    gusse_number = int(input("Enter your gusse number : "))

    if(gusse_number == random_number) :
        tries+=1
        print("You are right.")
        break

    elif(gusse_number<random_number):
        tries+=1
        print("Number is grater than your gusse number. ")
  

    else :
        print("Number is less than your gusse number. ")
        tries+=1
  

print("Your score is : ",tries)
