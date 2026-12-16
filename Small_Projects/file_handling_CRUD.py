from pathlib import Path
from os import remove

def show_file_and_dic():
    path = Path('')
    iteams = (list)(path.rglob('*'))
    for i,iteam in enumerate(iteams):
        print(i," : ",iteam)

        
def create_file():

    show_file_and_dic()
    try:
        file_name = input("Enter file name : ")

        p = Path(file_name)
        if not p.exists :
            with open(file_name,"w") as fs:
                data = input("Enter data you want to insert : ")
                fs.write(data)
                print("File creating succesfully ! ")
        else:
            print("File already exties ! ")
    except Exception as err:
        print("Error occur as : ", err)

def write_file():
    try:
        show_file_and_dic()
        file_name = input("Enter file name : ")
        p = Path(file_name)

        if p.exists() and p.is_file():
            data = input("Enter data want to write : ")
            with open(p,"w") as fs:
                fs.write(data)
        else :
            print("file don't extiest ! ")  
            isCreate = input("Do you want to create file ? (Y/n) : ") 
            if isCreate:
                 with open(p,"w") as fs:
                                fs.write(data)
        

        print("writing function close successfully ! ")  
    except Exception as err:
        print("Error occure due to ",err)


def update_file():
     try:
        show_file_and_dic()
        file_name = input("Enter file name : ")
        file_path = Path(file_name)

        print("Press 1 for rename file name.")
        print("Press 2 for append new data in file.")
        print("Press 3 for overwrite file data.")

        choice = int(input("Please enter operation number : "))

        if(choice==1):
            new_file_name = input("Enter file new name : ")
            file_path.rename(new_file_name)

        elif (choice==2):
            with open(file_name,'a') as fs :
                new_data = input("Enter data : ")
                fs.write(new_data)
        else:
            with open(file_name,'w') as fs :
                            new_data = input("Enter data : ")
                            fs.write(new_data)
        print("Update operation complate successfully ! ")
     except Exception as err :
          print("Something went wrong ! Err is : ",err)

def delete_file():
     try:
        show_file_and_dic()
        file_name = input("Enter file name : ")
        file_path = Path(file_name)
        remove(file_path)

        print("Delete operation complted succesfully ! ")

     except Exception as err:
          print("Something went wrong ! err is : ",err)

def read_file():
     try:
        show_file_and_dic()
        file_name = input("Enter file name : ")
        with open(file_name,'r') as fs:
             fs.read()
        print("Read opertion complted successfully ! ")
     except Exception as err :
            print("Something went wrong ! err is : ",err)

print("press 1 for creating file : ")
print("press 2 for writing file : ")
print("press 3 for updating file : ")
print("press 4 for deleting file : ")
print("press 5 for read file : ")


choice  = int(input("Enter operation : "))

if choice==1 :
    create_file()

elif choice==2:
    write_file()

elif choice == 3:
     update_file()

elif choice==4:
     delete_file()

elif choice == 5:
     read_file()

else:
     print("Invalid opertion! ")
