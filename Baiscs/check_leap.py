year = int(input("Enter year : "))

if(year%400==0 or (year%4==0 and year%100!=0)):
    print(f"Year {year} is leap yeap.")
else :
        print(f"Year {year} is not leap yeap.")
