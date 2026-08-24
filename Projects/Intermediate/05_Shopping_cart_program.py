foods=[]
prices =[]
total=0

while True:
    food = input("Enter a food to buy(q - Quit): ")
    if(food.lower() == "q"):
        break
    else:
        price = float(input(f"Enter the price of a {food} : $"))
        foods.append(food)
        prices.append(price)

print("---------- Your Cart ----------")
for item in foods:
    print(item)
for price in prices:
    total +=price
print("-----Bill-----")
print(f"Total will be: ${total}")