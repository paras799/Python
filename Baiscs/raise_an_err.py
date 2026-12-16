age = int(input("Enter your age : "))

try: 
    if(age<10 or age > 25):
        raise ValueError("You are not eligiable ! ")
    else:
        print("You are eligilable for addmission ! ")

except Exception as err:
    print(f"Err occur is  ",err)
    
finally:
    print("Addmission will start soon !")