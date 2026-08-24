print("Shopping Center")
print("--------------------------------------------------------")
bill=0
print("1)Gaming CPU - ₹45,000")
print("2)Gaming keyboard - ₹3,000")
print("3)Nerf Spiner - ₹5,600")
print("4)Gaming Mouse - ₹2,400")
item=int(input("Enter(1-4) for purchase"))
a=""
if(item==1):
        bill+=45000
        a="Gaming CPU"
if(item==2):
        bill+=3000
        a="Gaming keyboard"
if(item==3):
        bill+=5600
        a="Nerf Spiner"
if(item==4):
        bill+=2400
        a="Gaming Mouse"

else:
         print("Invalid Input")
    
print("---------------------------------------------------------")
print("                       Bill                              ")
print(f"Your Item of purchase - {a} ")
print(f"Amount to be paid - ₹{bill}")