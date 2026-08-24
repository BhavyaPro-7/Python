class Account():
    def __init__(self,balance,accountno):
        self.balance=balance
        self.accountno=accountno
    def credit(self,amount):
        if(amount>0):
            self.balance+=amount
            print("current balance is: ₹",self.balance)
        else:
            print("Invalid Input")
        
    def debit(self,amount):
        if(amount<=0):
            print("Invalid Input")
        elif(amount<=self.balance):
            self.balance-=amount
            print("current balance is: ₹",self.balance)
        else:
            print("Insufficient Balance")
    def check_balance(self):
        print("Current Balance: ₹",self.balance)

accounts={
1:Account(1000,1),          
2:Account(1000,2),            
3:Account(1000,3),            
4:Account(1000,4)             
}
while True:
    try:
        acc_number=int(input("\nEnter your account number[1-4](0-Exit)"))
    except:
        print("Invalid account number")
        continue
    if(acc_number not in accounts):
        print("Account not found")
        continue
    if(acc_number==0):
        break
    acc=accounts[acc_number]
    while True:
        a=input("\n'C'-Credit,'D'-Debit,'Check',''Switch,'Exit' : \n" )
        if(a.lower()=="c"):
            try:
                acc.credit(int(input("Enter the amount: ₹")))
            except:
                print("Invalid Input")
                continue
        elif(a.lower()=="d"):
            try:
                acc.debit(int(input("Enter amount: ₹")))
            except:
                print("Invalid input")
                continue
        elif(a.lower()=="check"):
            acc.check_balance()
        elif(a.lower()=="switch"):
            break
        elif(a.lower()=="exit"):
            exit()
        else:
            print("Invalid Input")