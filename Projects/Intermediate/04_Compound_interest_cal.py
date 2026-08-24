principle=0
rate=0
time=0
while True:
    principle=float(input("Enter the principle amount: ₹"))
    if principle<0:
        print("Principle can't be negative or zero: ")
    else:
        break
while True:
    rate=float(input("Enter the rate of interest: "))
    if rate<0:
        print("Rate can't be negative or zero: ₹")
    else:
        break
while True:
    time=float(input("Enter the no.of years invested for: "))
    if time<0:
        print("Time can't be negative or zero")
    else:
        break
amount = principle*pow((1+rate/100),time)
print(f"Your final amount to claim after investing ₹{principle}, at the rate of {rate}% for {time}year/s is : ₹{amount:.2f}")