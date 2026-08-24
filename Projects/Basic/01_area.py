while True:
    select=(input("1-Square,2-Rectangle,3-Cirlce,4-Triangle\n"))
    if(select=="1"):
        a=int(input("Enter the side lenght(cm)"))
        print(f"The area of your square is {a*a} cm\n")
    if(select=="2"):
        a=int(input("Lenght: "))
        b=int(input("Breadth: "))
        print(f"The area of your rectangle is {a*b} cm\n")
    if(select=="3"):
        a=int(input("Radius: \n"))
        print(f"The area of your cirlce is {3.14*a*a}\n")
    if(select=="4"):
        a=int(input("Base: "))
        b=int(input("Height: "))
        print(f"The area of your Triangle is {0.5*a*b}\n")
    else:
        print("Invalid Input\n")
    ask=input("Do you want to continue?: ")
    if(ask.lower()=="yes"):
        continue
    else:
        break