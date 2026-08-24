while True:
    weight= float(input("Enter your weight: "))
    unit=input("Unit(kg/pound): ")
    if(unit.lower() == "kg"):
        print("Converted wieght = ",round(weight*2.20462,3),"pounds")
    elif(unit.lower()=="pounds"):
        print("Converted weight = ",round(weight/2.20462,3),"kilograms")
    else:
        print("Invalid output")
        continue
    ask=input("Do you want to continue? (yes/no): ")
    if(ask.lower()=="yes"):
        continue
    else:
        break   