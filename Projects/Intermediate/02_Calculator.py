import math
print("Calculator!!")
while True:
    operation=input("Enter +,-,x,/,**,%,sqrt for the particular operation\n")
    try:
        if(operation.lower()=="sqrt"):
            num=float(input("Enter number: "))
            print(math.sqrt(num))
            if(num<0):
                print("Invalid number")
                continue
        else:
            num1=float(input("Num1: "))
            num2=float(input("Num2: "))
            if(operation == "+"):
                result=num1+num2
            elif(operation == "-"):
                result=num1-num2
            elif(operation.lower() == "x"):
                result=num1*num2
            elif(operation == "/"):
                if(num2==0):
                    print("Cannot divide by zero")
                else:
                    result=num1/num2
            elif(operation=="**"):
                result=num1**num2
            elif(operation=="%"):
                result=num1%num2
            elif(operation.lower()=="sqrt"):
                num=float(input("Enter the number to be Square root"))
                result=math.sqrt(num)
            else:
                print("Invalid output")
            print(f"{num1} {operation} {num2} = {result}")
    except ValueError:
        print("Please enter valid number")
        continue
    ask=input("Do you want to continue? (y/n)").lower()
    if(ask=="n"):
        break
